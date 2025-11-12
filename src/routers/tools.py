from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..tools.mcp_runtime import list_tools, call_tool

router = APIRouter()

class ToolCall(BaseModel):
    name: str
    arguments: dict

@router.get("/")
async def catalog():
    return {"tools": list_tools()}

@router.post("/invoke")
async def invoke(call: ToolCall):
    try:
        result = await call_tool(call.name, **call.arguments)
        return {"tool": call.name, "result": result}
    except KeyError:
        raise HTTPException(status_code=404, detail=f"Unknown tool: {call.name}")