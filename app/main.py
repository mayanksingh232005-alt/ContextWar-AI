
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from app.models.schemas import (
    ContextWarRequest,
    ContextWarResponse
)

from app.agents.document_agent import DocumentAgent
from app.engine.reasoning import UnifiedReasoningEngine


app = FastAPI(
    title="ContextWar AI",
    description="Evidence-Based AI Decision Agent",
    version="2.1.0"
)

document_agent = DocumentAgent()
reasoning_engine = UnifiedReasoningEngine()

FRONTEND_FILE = (
    Path(__file__).parent / "static" / "index.html"
)


@app.get("/")
def home():
    return FileResponse(FRONTEND_FILE)


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/evaluate", response_model=ContextWarResponse)
def evaluate_case(request: ContextWarRequest):
    try:
        processed = document_agent.process_documents(
            request.documents
        )

        result = reasoning_engine.evaluate(processed)

        return ContextWarResponse(
            case_id=request.case_id,
            decision=result["decision"],
            evidence=result["evidence"]
        )

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
