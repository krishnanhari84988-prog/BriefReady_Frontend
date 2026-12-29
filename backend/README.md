# BriefReady backend (FastAPI)

## Run (Python 3.10+)
    python -m venv .venv
    .venv\Scripts\activate          # Windows
    source .venv/bin/activate       # Mac/Linux
    pip install -r requirements.txt
    copy .env.example .env          # Mac/Linux: cp .env.example .env
    uvicorn main:app --reload --port 8000

API docs: http://localhost:8000/docs

## Frontend
In the frontend root `.env`: `VITE_API_URL=http://localhost:8000`, then restart `npm run dev`.

## AI mode
Put an API key in `.env` (`LLM_API_KEY`). The `X-Analysis-Mode` response header says `ai` or `rules`.
Without a key, or if the AI call fails, keyword rules are used (English keywords only).

## Tests
    python -m pytest
