slack-mcp-langgraph-template/
├─ README.md
├─ .env.example
├─ requirements.txt
├─ Dockerfile
├─ docker-compose.yml
├─ Makefile
├─ .gitignore
├─ .pre-commit-config.yaml
└─ src/
├─ main.py
├─ app.py
├─ domain/
│ ├─ __init__.py
│ ├─ entities/
│ │ ├─ __init__.py
│ │ └─ query.py
│ └─ services/
│ ├─ __init__.py
│ └─ scorer.py
├─ application/
│ ├─ __init__.py
│ ├─ interfaces/
│ │ ├─ __init__.py
│ │ ├─ tool_protocol.py
│ │ └─ graph_protocol.py
│ └─ use_cases/
│ ├─ __init__.py
│ └─ run_text_to_sql.py
├─ infrastructure/
│ ├─ __init__.py
│ ├─ config.py
│ ├─ logging.py
│ ├─ http.py
│ ├─ slack/
│ │ ├─ __init__.py
│ │ └─ signing.py
│ └─ persistence/
│ ├─ __init__.py
│ └─ memory_state.py
├─ routers/
│ ├─ __init__.py
│ ├─ slack.py
│ ├─ agent.py
│ └─ tools.py
├─ agent/
│ ├─ __init__.py
│ ├─ state.py
│ ├─ graph.py
│ └─ nodes/
│ ├─ __init__.py
│ ├─ query_rewriter_node.py
│ └─ schema_agent_node.py
└─ tools/
├─ __init__.py
├─ mcp_runtime.py # faux MCP runtime: @tool decorator + registry
└─ mcp_tools.py # your tools exposed to the LLM / Slack


tests/
├─ __init__.py
├─ test_slack_signature.py
└─ test_graph_happy_path.py


# Slack · MCP · LangGraph — Clean Architecture Template


This repository wires **Slack → FastAPI → Tools (@tool) → LangGraph** with Clean Architecture. The `@tool` decorator is implemented via a small faux MCP runtime so each tool behaves like an **API call** (stateless, execute → return → close). Swap it for the official MCP SDK when ready.


## Architecture (Mermaid)


```mermaid
flowchart LR
S[Slack Slash Command] -->|HTTP POST| F[FastAPI /slack/events]
F --> T[/Tools API /tools/invoke/]
T -->|@tool: text_to_sql| G[LangGraph Pipeline]
G --> R[SQL + Logs]
R --> F
F --> S

cp .env.example .env
make dev # or: docker compose up --build