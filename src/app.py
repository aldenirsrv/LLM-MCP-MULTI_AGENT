import importlib, pkgutil
from fastapi import FastAPI
from .infrastructure.logging import setup_logging
from .routers import slack, agent, tools

# 👇 importação que garante o registro das ferramentas
from . import tools as tools_pkg
from src.presentation.error_handlers import register_exception_handlers


def build_app() -> FastAPI:
    setup_logging()
    app = FastAPI(title="Slack · MCP · LangGraph")
    # Register error handlers
    register_exception_handlers(app)

    # Auto-importa todos os módulos em src/tools/
    for _, mod_name, _ in pkgutil.iter_modules(tools_pkg.__path__):
        importlib.import_module(f"{tools_pkg.__name__}.{mod_name}")

    app.include_router(slack.router, prefix="/slack", tags=["slack"])
    app.include_router(agent.router, prefix="/query", tags=["agent"])
    app.include_router(tools.router, prefix="/tools", tags=["tools"])

    @app.get("/health")
    async def health():
        return {"status": "ok"}

    return app