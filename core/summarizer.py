def quick_summary(task_title: str, payload: dict) -> str:
    goal = payload.get('goal') or payload.get('objective') or 'N/A'
    return f'Task: {task_title} â€” Objective: {goal}'
