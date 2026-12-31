"""FastAPI application entry point."""

from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv

from app.ai_client import generate_answer
from app.schemas import ChatRequest, ChatResponse

load_dotenv()

app = FastAPI(
    title="AI Engineering Copilot API",
    description="A minimal engineering assistant API powered by the OpenAI Responses API.",
    version="0.1.0",
)


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/chat", response_model=ChatResponse, tags=["chat"])
def chat(request: ChatRequest) -> ChatResponse:
    try:
        result = generate_answer(request.message, request.system_prompt)
        return ChatResponse(**result)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:  # Keep provider details out of the public response.
        raise HTTPException(status_code=502, detail="The AI provider request failed") from exc
