from ..state import GlobalState


async def query_rewriter_node(state: GlobalState) -> GlobalState:
    q = state.original_query.strip()
    state.logs.append(f"✏️ Rewriting query: {q}")
    # Naive rewrite
    state.original_query = q.replace("show", "select")
    return state