from typing import AsyncIterator
from langgraph.graph import Graph, END
from .state import GlobalState
from .nodes.query_rewriter_node import query_rewriter_node
from .nodes.schema_agent_node import schema_agent_node


def build_text_to_sql_graph() -> Graph:
    graph = Graph()

    graph.add_node("query_rewriter_node", query_rewriter_node)
    graph.add_node("schema_agent_node", schema_agent_node)

    # Define o fluxo: reescrita → schema → END
    graph.set_entry_point("query_rewriter_node")
    graph.add_edge("query_rewriter_node", "schema_agent_node")
    graph.add_edge("schema_agent_node", END)  # ✅ Added END edge

    return graph


async def run_pipeline(query: str, session_id: str = "demo_session") -> dict:
    from .state import GlobalState
    state = GlobalState(
        user_id="demo_user",
        session_id=session_id,
        original_query=query,
        logs=[],
    )

    graph = build_text_to_sql_graph()
    compiled = graph.compile()

    result = await compiled.ainvoke(state)

    if not result:
        raise RuntimeError("Pipeline returned no result. Ensure your final node returns the state.")

    return {
        "sql": getattr(result, "sql", None),
        "logs": getattr(result, "logs", []),
    }


async def stream_pipeline(query: str, session_id: str = "demo_session") -> AsyncIterator[dict]:
    state = GlobalState(
        user_id="demo_user",
        session_id=session_id,
        original_query=query,
        logs=[],
    )
    graph = build_text_to_sql_graph()
    compiled = graph.compile()
    
    async for step in compiled.astream(state):
        yield {"event": "step", "message": str(step)}
    
    yield {"event": "done"}