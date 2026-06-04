from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.llm_client import generate_professional_prompt
from backend.schemas import PromptRequest, PromptResponse


app = FastAPI(
    title="Coding Prompt Architect API",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8501",
        "http://127.0.0.1:8501",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "status": "ok",
        "message": "Coding Prompt Architect API is running.",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
    }


@app.post("/api/v1/prompts/generate", response_model=PromptResponse)
def generate_prompt(request: PromptRequest) -> PromptResponse:
    try:
        professional_prompt = generate_professional_prompt(request)
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    return PromptResponse(professional_prompt=professional_prompt)