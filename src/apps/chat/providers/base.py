from __future__ import annotations

from dataclasses import dataclass

from apps.profiles.models import ParentProfile


@dataclass
class AIResponse:
    content: str
    metadata: dict


class AIProvider:
    """Provider interface for AI answer generation."""

    def generate_response(self, message: str, parent_profile: ParentProfile) -> AIResponse:
        raise NotImplementedError
