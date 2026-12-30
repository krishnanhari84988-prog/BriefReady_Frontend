BriefReady
Turn vague project requests into clear, actionable briefs.
Paste one client request and BriefReady sorts what it finds into three groups:
Status	Meaning
Confirmed	Clearly stated, with the client's words as evidence
Unclear	Mentioned, but too vague or contradictory to act on
Missing	Not mentioned, so it remains an open question
It also produces an editable draft brief, a checklist and prioritised client questions.
Tech stack
Frontend: React, Vite, Tailwind CSS
Backend: Python, FastAPI, Pydantic
AI: Gemini, through its OpenAI-compatible API
Tests: Pytest
Project structure
```
backend/
  main.py        API endpoints
  llm.py         AI prompt, call and quote checks
  rules.py       Keyword fallback
  outputs.py     Draft brief and checklist
  schemas.py     Request and response models
  evaluate.py    Sample requests for checking the AI
  tests/         Automated tests
src/             Frontend
```
Setup
You need Python 3.10+, Node.js LTS and a Gemini API key from Google AI Studio.
1. Backend
```
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Mac/Linux
pip install -r requirements.txt
copy .env.example .env          # Mac/Linux: cp .env.example .env
```
Set these in `backend/.env`:
```
LLM_API_KEY=your_key
LLM_MODEL=gemini-3.5-flash-lite
LLM_TIMEOUT=90
```
Start the server:
```
uvicorn main:app --reload --port 8000
```
API docs: http://localhost:8000/docs
2. Frontend
Create `.env` in the project root:
```
VITE_API_URL=http://localhost:8000
```
In a second terminal, from the project root:
```
npm install
npm run dev
```
Open the address Vite prints, usually http://localhost:5173. To build for production, run `npm run build`.
API
`GET /health` shows whether an AI key is configured.
`POST /analyse` accepts a request of 5 to 5000 characters:
```json
{ "request": "Build a modern website quickly for my business." }
```
The response contains `confirmed`, `unclear`, `missing`, `questions`, `brief` and `checklist`. Each item has `title`, `detail`, `quote` and `category` (deliverable, feature, constraint, date, responsibility or other).
The `X-Analysis-Mode` response header is `ai` or `rules`.
Testing
From the `backend` folder:
```
python -m pytest          # automated tests, no key needed
python evaluate.py        # sample requests against the real AI
python evaluate.py 1 3    # only samples 1 to 3
```
Privacy
The request text is sent to Google's Gemini API. On the free tier, Google may use it to improve its products, so do not paste passwords or sensitive data.
The backend does not store requests.
Keep API keys in `backend/.env` and never commit them.
Known limitations
A matching quote shows the words exist, not that they support the claim. Review every result.
If the AI call fails, weaker keyword rules answer instead, and the screen does not say so.
Without `VITE_API_URL`, the frontend uses its own local demo rules.
The frontend builds its own brief and checklist and does not yet show the backend's versions.
Only the brief text can be edited, not individual items.
One message at a time. No accounts, estimates or contracts.
Team: Ultimate Chaos
Role	Member
Frontend	Hari Krishnan
Backend and integration	Ansh Thakur
AI, prompts and evaluation	Ankit Yadav
Testing, design and documentation	Aryan Tomar
