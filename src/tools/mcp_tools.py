from .mcp_runtime import tool
from ..domain.services.scorer import DriverScorer
from ..agent.graph import run_pipeline

@tool(name="get_driver_score", description="Return driver engagement score by driver_id")
def get_driver_score(driver_id: str):
    score = DriverScorer().score(driver_id)
    return {"driver_id": driver_id, "score": score}


@tool(name="text_to_sql", description="Run Text-to-SQL pipeline and return final SQL")
async def text_to_sql(query: str, session_id: str | None = None):
    result = await run_pipeline(query=query, session_id=session_id or "demo_session")
    return result