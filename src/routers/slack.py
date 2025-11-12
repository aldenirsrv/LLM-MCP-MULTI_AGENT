from fastapi import APIRouter, Request, Depends
from fastapi.responses import PlainTextResponse, JSONResponse
from ..infrastructure.slack.signing import verify_slack_signature
from ..tools.mcp_runtime import call_tool


router = APIRouter()




@router.post("/events")
async def events(request: Request, _=Depends(verify_slack_signature)):
    body = await request.json()


    # URL Verification challenge
    if body.get("type") == "url_verification":
        return PlainTextResponse(body.get("challenge", ""))


    # Basic event routing example
    event = body.get("event", {})
    text = event.get("text", "")


    if text.startswith("/sql "):
        query = text.removeprefix("/sql ").strip()
        result = await call_tool("text_to_sql", query=query, session_id=event.get("user"))
        return JSONResponse({"response_type": "ephemeral", "text": f"SQL: `{result['sql']}`"})


    return JSONResponse({"ok": True})