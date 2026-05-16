"""
chat_service.py
---------------
RAG-based diet and nutrition chat assistant.

Flow per message:
  1. Embed the user query (OpenAI text-embedding-3-small)
  2. MongoDB Atlas $vectorSearch → retrieve relevant nutrition knowledge
  3. Fetch user profile + diet plan from MongoDB → personalised context
  4. Load recent chat history for conversational continuity
  5. Build system prompt with user context + retrieved knowledge
  6. Call GPT-4o-mini for response generation
  7. Persist both messages to chat_histories collection
  8. Return the assistant reply
"""
from datetime import datetime, timezone

from bson import ObjectId
from fastapi import HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from openai import AsyncOpenAI

from app.core.config import settings
from app.models.profile import ProfileDocument, ActivityLevel, FitnessGoal
from app.schemas.chat import MessageSchema


class ChatService:
    def __init__(self, db: AsyncIOMotorDatabase) -> None:
        self.db = db
        self.knowledge_col = db["nutrition_knowledge"]
        self.chat_col = db["chat_histories"]
        self._openai: AsyncOpenAI | None = None

    @property
    def _is_openrouter(self) -> bool:
        return settings.OPENAI_API_KEY.startswith("sk-or-")

    @property
    def _embed_model(self) -> str:
        return "openai/text-embedding-3-small" if self._is_openrouter else "text-embedding-3-small"

    @property
    def _chat_model(self) -> str:
        return "openai/gpt-4o-mini" if self._is_openrouter else "gpt-4o-mini"

    @property
    def openai(self) -> AsyncOpenAI:
        if self._openai is None:
            if not settings.OPENAI_API_KEY:
                raise HTTPException(
                    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                    detail="OpenAI API key not configured. Add OPENAI_API_KEY to backend/.env",
                )
            self._openai = AsyncOpenAI(
                api_key=settings.OPENAI_API_KEY,
                **({"base_url": "https://openrouter.ai/api/v1"} if self._is_openrouter else {}),
            )
        return self._openai

    async def ensure_indexes(self) -> None:
        await self.chat_col.create_index([("user_id", 1), ("created_at", 1)])

    # ── Embedding ─────────────────────────────────────────────────────────────

    async def embed(self, text: str) -> list[float]:
        response = await self.openai.embeddings.create(
            model=self._embed_model,
            input=text,
        )
        return response.data[0].embedding

    # ── Knowledge retrieval via vector search ─────────────────────────────────

    async def retrieve_knowledge(self, query_embedding: list[float], top_k: int = 5) -> list[str]:
        """Run MongoDB Atlas $vectorSearch and return formatted knowledge chunks."""
        pipeline = [
            {
                "$vectorSearch": {
                    "index": "nutrition_vector_index",
                    "path": "embedding",
                    "queryVector": query_embedding,
                    "numCandidates": 50,
                    "limit": top_k,
                }
            },
            {"$project": {"title": 1, "content": 1, "_id": 0}},
        ]
        try:
            results = await self.knowledge_col.aggregate(pipeline).to_list(top_k)
            return [f"{r['title']}: {r['content']}" for r in results]
        except Exception:
            # Index not yet ready or Atlas tier limitation — proceed without knowledge context
            return []

    # ── User context ──────────────────────────────────────────────────────────

    async def retrieve_user_context(self, user_id: str) -> str:
        """Build a plain-text summary of the user's profile and diet plan for the LLM."""
        profile_doc = await self.db["profiles"].find_one({"user_id": ObjectId(user_id)})
        if not profile_doc:
            return "The user has not yet created a profile. Encourage them to set up their profile on the dashboard."

        profile = ProfileDocument(
            _id=str(profile_doc["_id"]),
            user_id=str(profile_doc["user_id"]),
            **{k: v for k, v in profile_doc.items() if k not in ("_id", "user_id")},
        )

        lines = [
            f"Name: {profile.name}",
            f"Age: {profile.age}",
            f"Gender: {profile.gender}",
            f"Height: {profile.height_cm} cm",
            f"Weight: {profile.weight_kg} kg",
            f"BMI: {profile.bmi} ({profile.bmi_category})",
            f"Daily Calorie Target: {profile.daily_calories} kcal/day",
            f"Activity Level: {profile.activity_level}",
            f"Fitness Goal: {profile.fitness_goal}",
            f"Dietary Preference: {profile.dietary_preference}",
        ]
        if profile.preferred_cuisines:
            lines.append(f"Preferred Cuisines: {', '.join(profile.preferred_cuisines)}")
        if profile.allergies:
            lines.append(f"Allergies/Restrictions: {', '.join(profile.allergies)}")

        plan_doc = await self.db["diet_plans"].find_one({"user_id": ObjectId(user_id)})
        if plan_doc:
            lines.append(f"30-Day Diet Plan: generated, target {plan_doc.get('target_calories')} kcal/day")
            cuisines = plan_doc.get("preferred_cuisines", [])
            if cuisines:
                lines.append(f"Plan Cuisine Focus: {', '.join(cuisines)}")
        else:
            lines.append("30-Day Diet Plan: not yet generated")

        return "\n".join(lines)

    # ── Chat history ──────────────────────────────────────────────────────────

    async def _get_history_for_llm(self, user_id: str, limit: int = 6) -> list[dict]:
        """Return the last N messages (oldest first) formatted for the OpenAI messages list."""
        cursor = (
            self.chat_col.find({"user_id": ObjectId(user_id)})
            .sort("created_at", -1)
            .limit(limit)
        )
        docs = await cursor.to_list(limit)
        docs.reverse()
        return [{"role": d["role"], "content": d["content"]} for d in docs]

    async def get_history_response(self, user_id: str, limit: int = 40) -> list[MessageSchema]:
        """Return recent messages for the frontend chat panel."""
        cursor = (
            self.chat_col.find({"user_id": ObjectId(user_id)})
            .sort("created_at", 1)
            .limit(limit)
        )
        docs = await cursor.to_list(limit)
        return [
            MessageSchema(role=d["role"], content=d["content"], created_at=d["created_at"])
            for d in docs
        ]

    async def clear_history(self, user_id: str) -> None:
        await self.chat_col.delete_many({"user_id": ObjectId(user_id)})

    # ── Main chat method ──────────────────────────────────────────────────────

    async def chat(self, user_id: str, message: str) -> str:
        # 1. Embed the query
        query_embedding = await self.embed(message)

        # 2. Vector search — relevant nutrition knowledge
        knowledge_chunks = await self.retrieve_knowledge(query_embedding)

        # 3. Personalised user context from MongoDB
        user_context = await self.retrieve_user_context(user_id)

        # 4. Recent conversation history
        history = await self._get_history_for_llm(user_id, limit=6)

        # 5. Build system prompt
        knowledge_text = (
            "\n\n".join(knowledge_chunks)
            if knowledge_chunks
            else "No specific knowledge retrieved — use general nutrition expertise."
        )
        system_prompt = (
            "You are a personalised diet and nutrition assistant embedded in the DietPlanner app. "
            "You give evidence-based, practical, and encouraging dietary advice tailored to the user.\n\n"
            f"USER PROFILE:\n{user_context}\n\n"
            f"RELEVANT NUTRITION KNOWLEDGE:\n{knowledge_text}\n\n"
            "Guidelines:\n"
            "- Answer only diet, nutrition, BMI, calories, meal planning, and health-related questions.\n"
            "- Always reference the user's specific BMI, calorie target, fitness goal, or dietary "
            "preference when relevant to personalise your answer.\n"
            "- Keep responses concise and practical (2–4 short paragraphs).\n"
            "- Be warm, supportive, and encouraging.\n"
            "- For medical conditions or symptoms, advise the user to consult a healthcare professional.\n"
            "- If the user asks something unrelated to diet/health, politely redirect them."
        )

        # 6. Assemble message list for GPT
        messages: list[dict] = [{"role": "system", "content": system_prompt}]
        messages.extend(history)
        messages.append({"role": "user", "content": message})

        # 7. Call GPT-4o-mini
        completion = await self.openai.chat.completions.create(
            model=self._chat_model,
            messages=messages,
            max_tokens=600,
            temperature=0.7,
        )
        answer = (
            completion.choices[0].message.content
            or "I couldn't generate a response. Please try again."
        )

        # 8. Persist both turns to MongoDB
        now = datetime.now(timezone.utc)
        await self.chat_col.insert_many([
            {"user_id": ObjectId(user_id), "role": "user", "content": message, "created_at": now},
            {"user_id": ObjectId(user_id), "role": "assistant", "content": answer, "created_at": now},
        ])

        return answer
