from typing import Dict, Any
from ai_agent.core.ai_engine import generate
from ai_agent.core.summarizer import quick_summary
from ai_agent.utils.json_builder import build_task_json

class Tool:
    name = 'task_14_social_media_management'

    @staticmethod
    def handle(payload: Dict[str, Any]) -> Dict[str, Any]:
        task_title = payload.get('task_title', 'Untitled Task')
        assignees = payload.get('assignees', [])
        deadline = payload.get('deadline', '')
        inputs = payload.get('inputs', {})

        # Ù†Ù…ÙˆØ°Ø¬ Ø£ÙˆÙ„ÙŠ: Ø¯Ù…Ø¬ Ø¨Ø¹Ø¶ Ø§Ù„Ø­Ù‚ÙˆÙ„
        prompt = f\"\"\"Generate organized description for: {task_title}
Inputs: {inputs}
\"\"\"
        organized = {'generated_text': generate(prompt)}
        summary = quick_summary(task_title, {'objective': inputs.get('objective')})

        return build_task_json(task_title, deadline, assignees, organized, summary)

# ÙƒØ§Ø¦Ù† Ø§Ù„Ø£Ø¯Ø§Ø© Ù„Ù„ØªØ³Ø¬ÙŠÙ„ ÙÙŠ registry
tool = Tool()
