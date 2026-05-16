# DietPlanner — AI-Powered 30-Day Diet Planner

A full-stack web application that generates personalised 30-day meal plans and answers nutrition questions using a RAG-based AI assistant.

---

## Features

- **BMI & Calorie Calculator** — Automatically computed from the user's profile (height, weight, age, activity level)
- **Smart Health Alerts** — Real-time warnings when a fitness goal conflicts with the user's BMI (e.g. selecting Weight Loss with an underweight BMI)
- **Cuisine Preference Filtering** — Meal plans filtered by preferred cuisines: Indian, Mediterranean, Italian, Asian, American, Mexican, International
- **AI-Generated 30-Day Meal Plan** — Personalised breakfast, lunch, dinner, and snack for every day of the month with calorie counts, macros (protein / carbs / fat), and ingredient lists
- **Week-by-Week Navigation** — Browse and plan ahead across all 4 weeks
- **RAG Diet Assistant** — Floating AI chatbot that retrieves the user's live profile, runs semantic vector search over a nutrition knowledge base, and generates personalised responses via GPT-4o-mini
- **Persistent Chat History** — Conversation stored in MongoDB and restored on every session
- **JWT Authentication** — Secure sign-up, login, and protected API routes

---

## Tech Stack

| Layer | Technologies |
|---|---|
| **Frontend** | React · Vite · TypeScript · Tailwind CSS · ShadCN UI · Zustand |
| **Backend** | FastAPI (Python) · MongoDB Atlas · Motor (async driver) · Pydantic |
| **AI / RAG** | OpenAI `text-embedding-3-small` · GPT-4o-mini · MongoDB Atlas Vector Search |
| **Auth** | JWT Bearer tokens |

---

## Project Structure

```
dietplanner/
├── backend/
│   ├── app/
│   │   ├── api/routes/        # FastAPI route handlers (auth, profile, diet_plan, chat)
│   │   ├── core/              # Config, database connection, security
│   │   ├── data/              # Meal library + nutrition knowledge base
│   │   ├── models/            # MongoDB document models
│   │   ├── schemas/           # Pydantic request/response schemas
│   │   ├── services/          # Business logic (diet plan generation, RAG chat)
│   │   └── scripts/           # One-time seed script for vector knowledge base
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── src/
    │   ├── api/               # Axios API clients
    │   ├── components/        # UI components (chat panel, profile form, diet plan view)
    │   ├── hooks/             # Custom React hooks
    │   ├── pages/             # Page-level components
    │   ├── store/             # Zustand state stores
    │   └── types/             # TypeScript interfaces
    ├── package.json
    └── vite.config.ts
```

---

## Getting Started

### Prerequisites

- Node.js 18+
- Python 3.11+
- MongoDB Atlas account (free tier works)
- OpenAI API key (or OpenRouter key)

---

### 1. Clone the repository

```bash
git clone https://github.com/rashmipalanisamy/AI-powered-Diet-Planner.git
cd AI-powered-Diet-Planner
```

---

### 2. Backend Setup

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Copy the environment template and fill in your values:

```bash
cp .env.example .env
```

**`backend/.env`**
```
MONGODB_URL=mongodb+srv://<user>:<password>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
DATABASE_NAME=dietplanner
JWT_SECRET_KEY=your-super-secret-key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
APP_NAME=DietPlanner
DEBUG=false
ALLOWED_ORIGINS=http://localhost:5173
OPENAI_API_KEY=sk-...
```

Seed the nutrition knowledge base (required once for the RAG chat assistant):

```bash
python -m app.scripts.seed_knowledge
```

> Wait 2–3 minutes for MongoDB Atlas to activate the vector search index before using the chat assistant.

Start the backend:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.

---

### 3. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The app will be available at `http://localhost:5173`.

---

## Environment Variables

| Variable | Description |
|---|---|
| `MONGODB_URL` | MongoDB Atlas connection string |
| `DATABASE_NAME` | Database name (default: `dietplanner`) |
| `JWT_SECRET_KEY` | Secret key for signing JWT tokens |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiry (default: 60) |
| `OPENAI_API_KEY` | OpenAI or OpenRouter API key |
| `ALLOWED_ORIGINS` | CORS origin for the frontend |

---

## RAG Architecture

```
User message
  → Embed query (text-embedding-3-small)
  → MongoDB Atlas $vectorSearch → relevant nutrition knowledge chunks
  → Fetch user profile + diet plan from MongoDB → personalised context
  → Load last 6 messages from chat history
  → Build system prompt (user context + knowledge chunks)
  → GPT-4o-mini chat completion
  → Persist both messages to MongoDB
  → Return response to frontend
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/auth/register` | Create account |
| POST | `/api/v1/auth/login` | Login, receive JWT |
| GET/POST/PUT/DELETE | `/api/v1/profile` | Manage user profile |
| POST | `/api/v1/diet-plan/generate` | Generate 30-day meal plan |
| GET | `/api/v1/diet-plan` | Retrieve current plan |
| POST | `/api/v1/chat/message` | Send chat message (RAG) |
| GET | `/api/v1/chat/history` | Load chat history |
| DELETE | `/api/v1/chat/history` | Clear chat history |
