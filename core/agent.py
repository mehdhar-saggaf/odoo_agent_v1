from .registry import TOOL_REGISTRY

def route_task(task_type: str, payload: dict) -> dict:
    tool = TOOL_REGISTRY.get(task_type)
    if not tool:
        return {"error": f"Unknown task_type: {task_type}"}
    return tool.handle(payload)
