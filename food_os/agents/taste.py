from __future__ import annotations

from typing import Dict, List

from .base import BaseAgent
from ..models import AgentProposal, FoodOption, Signals


class TasteAgent(BaseAgent):
    @property
    def name(self) -> str:
        return "taste"

    def evaluate(self, options: List[FoodOption], signals: Signals) -> AgentProposal:
        scores: Dict[str, Dict] = {}

        for opt in options:
            like_bonus = 0.0
            dislike_penalty = 0.0

            if any(tag in signals.taste.likes for tag in opt.tags):
                like_bonus = 1.0
            if any(tag in signals.taste.dislikes for tag in opt.tags):
                dislike_penalty = 1.0

            # Simple preference: 1 if liked, 0 if disliked, 0.5 neutral
            pref = 1.0 if like_bonus > 0 else 0.0 if dislike_penalty > 0 else 0.6

            breakdown = self._mk_breakdown(
                rationale="preference alignment",
                preference=pref,
            )
            scores[opt.id] = breakdown

        return AgentProposal(agent_name=self.name, option_scores=scores)


