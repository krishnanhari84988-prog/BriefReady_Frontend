import logging
import os

from dotenv import load_dotenv
from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware

from llm import analyse_with_llm
from outputs import add_outputs
from rules import analyse_with_rules
from schemas import AnalyseRequest, Brief

load_dotenv()
log = logging.getLogger("uvicorn.error")

app = FastAPI(title="BriefReady API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in os.getenv(
        "ALLOWED_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",") if o.strip()],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
    expose_headers=["X-Analysis-Mode"],
)


@app.get("/health")
def health():
    return {"status": "ok", "ai_configured": bool(os.getenv("LLM_API_KEY"))}


@app.post("/analyse", response_model=Brief)
async def analyse(body: AnalyseRequest, response: Response):
    if os.getenv("LLM_API_KEY"):
        try:
            brief = await analyse_with_llm(body.request)
            response.headers["X-Analysis-Mode"] = "ai"
            return add_outputs(brief)
        except Exception as error:  # demo must keep working if the provider fails
            log.warning("AI analysis failed, using rules: %s", type(error).__name__)
    response.headers["X-Analysis-Mode"] = "rules"
    return add_outputs(analyse_with_rules(body.request))
