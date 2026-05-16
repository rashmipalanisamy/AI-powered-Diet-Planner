"""
seed_knowledge.py
-----------------
One-time script: embeds the nutrition knowledge base and stores it in MongoDB Atlas.
Also creates the Atlas Vector Search index required for $vectorSearch queries.

Run from the backend/ directory:
    python -m app.scripts.seed_knowledge
"""
import asyncio
import sys

from openai import AsyncOpenAI

from app.core.config import settings
from app.core.database import close_db, connect_db, get_database
from app.data.nutrition_knowledge import NUTRITION_KNOWLEDGE


async def seed() -> None:
    print("Connecting to MongoDB Atlas...")
    await connect_db()
    db = get_database()
    collection = db["nutrition_knowledge"]

    is_openrouter = settings.OPENAI_API_KEY.startswith("sk-or-")
    embed_model = "openai/text-embedding-3-small" if is_openrouter else "text-embedding-3-small"
    client = AsyncOpenAI(
        api_key=settings.OPENAI_API_KEY,
        **({"base_url": "https://openrouter.ai/api/v1"} if is_openrouter else {}),
    )

    print("Clearing existing nutrition_knowledge collection...")
    await collection.delete_many({})

    print(f"\nEmbedding {len(NUTRITION_KNOWLEDGE)} knowledge entries with {embed_model}...")
    docs = []
    for i, entry in enumerate(NUTRITION_KNOWLEDGE, 1):
        text = f"{entry.title}\n{entry.content}"
        response = await client.embeddings.create(
            model=embed_model,
            input=text,
        )
        embedding = response.data[0].embedding
        docs.append(
            {
                "entry_id": entry.id,
                "title": entry.title,
                "content": entry.content,
                "category": entry.category,
                "embedding": embedding,
            }
        )
        print(f"  [{i:2d}/{len(NUTRITION_KNOWLEDGE)}] {entry.title}")

    await collection.insert_many(docs)
    print(f"\nInserted {len(docs)} documents into nutrition_knowledge.")

    # ── Create Atlas Vector Search index ──────────────────────────────────────
    print("\nCreating Atlas Vector Search index 'nutrition_vector_index'...")
    try:
        await collection.create_search_index(
            {
                "name": "nutrition_vector_index",
                "type": "vectorSearch",
                "definition": {
                    "fields": [
                        {
                            "type": "vector",
                            "path": "embedding",
                            "numDimensions": 1536,
                            "similarity": "cosine",
                        }
                    ]
                },
            }
        )
        print("Vector search index creation initiated successfully.")
        print(
            "\nIMPORTANT: Atlas takes 2–3 minutes to build the index.\n"
            "Wait until the index status shows 'Active' in the Atlas UI before testing chat.\n"
            "(Atlas UI → your cluster → Browse Collections → nutrition_knowledge → Search Indexes)"
        )
    except Exception as e:
        err = str(e).lower()
        if "already exists" in err or "duplicate" in err:
            print("Index 'nutrition_vector_index' already exists — skipping creation.")
        else:
            print(f"Could not create index automatically: {e}")
            print(
                "\nCreate it manually in the Atlas UI:\n"
                "  1. Go to Atlas → your cluster → Browse Collections\n"
                "  2. Select the 'nutrition_knowledge' collection → Search Indexes tab\n"
                "  3. Click 'Create Search Index' → choose 'Vector Search'\n"
                "  4. Index name: nutrition_vector_index\n"
                "  5. Field: path=embedding, numDimensions=1536, similarity=cosine\n"
            )

    await close_db()
    print("\nSeeding complete!")


if __name__ == "__main__":
    if not settings.OPENAI_API_KEY:
        print("ERROR: OPENAI_API_KEY is not set. Add it to backend/.env and retry.")
        sys.exit(1)
    asyncio.run(seed())
