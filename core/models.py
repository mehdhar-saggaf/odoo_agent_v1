from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class BaseTaskInput(BaseModel):
    task_title: str
    assignees: List[str]
    deadline: str  # ISO date
    inputs: Dict[str, Any] = Field(default_factory=dict)

class BaseTaskOutput(BaseModel):
    artifact_type: str = 'task_brief'
    organized_description: Dict[str, Any]
    summary: str
    delivery_date: str
    assignees: List[str]
