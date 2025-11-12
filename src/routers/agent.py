from fastapi import APIRouter
from fastapi.responses import StreamingResponse, JSONResponse
from pydantic import BaseModel
from ..agent.graph import stream_pipeline, run_pipeline
from ..infrastructure.config import settings

router = APIRouter()

class QueryPayload(BaseModel):
    query: str
    session_id: str | None = None


@router.post("/run")
async def run(payload: QueryPayload):
    result = await run_pipeline(query=payload.query, session_id=payload.session_id or "demo_session")
    return JSONResponse(result)


@router.post("/stream")
async def stream(payload: QueryPayload):
    if not settings.ENABLE_STREAMING:
        return JSONResponse({"error": "Streaming disabled"})

    async def event_stream():
        async for event in stream_pipeline(query=payload.query, session_id=payload.session_id or "demo_session"):
            yield f"data: {event}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")