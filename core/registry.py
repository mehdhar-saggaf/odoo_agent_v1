from typing import Dict
from importlib import import_module

# Ø³Ø¬Ù„Ù‘ Ø±Ø¨Ø· Ù†ÙˆØ¹ Ø§Ù„Ù…Ù‡Ù…Ø© Ø¨Ø§Ù„Ù…ÙØ¹Ø§Ù„Ø¬ (handler)
# Ø­Ø¯Ù‘Ø« Ø§Ù„Ù‚ÙŠÙ… Ø­Ø³Ø¨ Ø£Ø³Ù…Ø§Ø¡ Ø§Ù„Ù…Ø¬Ù„Ø¯Ø§Øª Ø¨Ø§Ù„Ø¶Ø¨Ø·
TOOL_REGISTRY: Dict[str, object] = {}

def _register(key: str, module_path: str):
    mod = import_module(module_path)
    TOOL_REGISTRY[key] = mod

# Ø£Ù…Ø«Ù„Ø© ØªØ³Ø¬ÙŠÙ„ (Ø­Ø¯Ù‘Ø« Ø£Ùˆ Ø£Ø¶Ù Ø­Ø³Ø¨ Ø§Ù„Ø­Ø§Ø¬Ø©)
try:
    _register("task_01_design", "ai_agent.tools.task_01_design.handler")
    _register("task_02_digital_campaigns", "ai_agent.tools.task_02_digital_campaigns.handler")
    _register("task_03_content_writing", "ai_agent.tools.task_03_content_writing.handler")
    _register("task_04_strategy_development", "ai_agent.tools.task_04_strategy_development.handler")
    _register("task_05_marketing_plan", "ai_agent.tools.task_05_marketing_plan.handler")
    _register("task_06_influencer_campaigns", "ai_agent.tools.task_06_influencer_campaigns.handler")
    _register("task_07_events", "ai_agent.tools.task_07_events.handler")
    _register("task_08_logistics", "ai_agent.tools.task_08_logistics.handler")
    _register("task_09_proofreading", "ai_agent.tools.task_09_proofreading.handler")
    _register("task_10_translation", "ai_agent.tools.task_10_translation.handler")
    _register("task_11_production", "ai_agent.tools.task_11_production.handler")
    _register("task_12_landing_page", "ai_agent.tools.task_12_landing_page.handler")
    _register("task_13_website_development", "ai_agent.tools.task_13_website_development.handler")
    _register("task_14_social_media_management", "ai_agent.tools.task_14_social_media_management.handler")
except Exception as e:
    # ÙÙŠ Ø­Ø§Ù„ Ø¹Ø¯Ù… ÙˆØ¬ÙˆØ¯ Ù…Ù„Ù handler Ø¨Ø¹Ø¯â€”Ù„Ø§ ØªÙˆÙ‚Ù Ø§Ù„ØªØ·Ø¨ÙŠÙ‚ Ø£Ø«Ù†Ø§Ø¡ Ø§Ù„ØªØ·ÙˆÙŠØ±
    pass
