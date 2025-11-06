from typing import Dict, Any, List

def build_task_json(task_title: str, delivery_date: str, assignees: List[str], organized: Dict[str, Any], summary: str) -> Dict[str, Any]:
    return {
        'task_title': task_title,
        'delivery_date': delivery_date,
        'assignees': assignees,
        'organized_description': organized,
        'summary': summary
    }
