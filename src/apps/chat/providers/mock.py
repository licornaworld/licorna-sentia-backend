from __future__ import annotations

from apps.chat.providers.base import AIProvider, AIResponse
from apps.profiles.models import ParentProfile


class MockAIProvider(AIProvider):
    def generate_response(self, message: str, parent_profile: ParentProfile) -> AIResponse:
        lowered = message.lower()
        if "sleep" in lowered:
            tip = "Build a consistent bedtime routine with low stimulation in the last 45 minutes."
        elif "tantrum" in lowered:
            tip = "Acknowledge emotions first, then set one clear boundary and offer two safe choices."
        else:
            tip = "Use empathy + structure: validate feelings, define expectations, and follow up calmly."

        return AIResponse(
            content=(
                f"Supportive guidance for {parent_profile.display_name}: {tip} "
                "This is educational support, not medical or psychological diagnosis."
            ),
            metadata={"provider": "mock", "safety": "non_diagnostic"},
        )
