from ..state import GlobalState


async def schema_agent_node(state: GlobalState) -> GlobalState:
    state.logs.append("🗂️ Inspecting schema and generating SQL…")
    # Fake SQL generation for demo
    state.sql = f"SELECT * FROM orders WHERE description ILIKE '%{state.original_query}%';"
    return state