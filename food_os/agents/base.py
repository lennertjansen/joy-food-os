from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Dict

from ..models import AgentProposal, FoodOption, Signals, ValueBreakdown


class BaseAgent(ABC):
    """Abstract base for all domain agents.

    Each agent evaluates candidate options given the current signals
    and returns a per-option score in [0, 1] with a brief rationale.
    """

    @property
    @abstractmethod
    def name(self) -> str:  # pragma: no cover - interface definition only
        raise NotImplementedError

    @abstractmethod
    def evaluate(self, options: list[FoodOption], signals: Signals) -> AgentProposal:
        raise NotImplementedError

    @staticmethod
    def _mk_breakdown(rationale: str, **components: float) -> ValueBreakdown:
        # Clamp components to [0, 1]
        clamped = {k: max(0.0, min(1.0, v)) for k, v in components.items()}
        return ValueBreakdown(components=clamped, rationale=rationale)


