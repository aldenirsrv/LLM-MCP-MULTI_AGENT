import pytest
import anyio
from src.agent.graph import run_pipeline


@pytest.mark.anyio
async def test_run_pipeline():
    res = await run_pipeline("show last 10 orders")
    assert "SELECT" in res["sql"].upper()