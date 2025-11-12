from typing import Any, Callable, Dict
import asyncio


_registry: Dict[str, Callable[..., Any]] = {}


def tool(name: str | None = None, description: str = ""):
    def decorator(fn: Callable[..., Any]):
        tool_name = name or fn.__name__
        _registry[tool_name] = fn
        fn.__tool_name__ = tool_name # type: ignore[attr-defined]
        fn.__description__ = description # type: ignore[attr-defined]
        async def _async_wrapper(**kwargs):
            if asyncio.iscoroutinefunction(fn):
                return await fn(**kwargs)
            return fn(**kwargs)
        _registry[f"{tool_name}::__async__"] = _async_wrapper
        return fn
    return decorator

def list_tools() -> dict:
    return {k: getattr(v, "__description__", "") for k, v in _registry.items() if not k.endswith("::__async__")}

async def call_tool(tool_name: str, **kwargs):
    wrapper = _registry.get(f"{tool_name}::__async__")
    if not wrapper:
        raise KeyError(f"Tool '{tool_name}' not registered")
    return await wrapper(**kwargs)