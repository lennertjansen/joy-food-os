from __future__ import annotations

from typing import Dict, List

from .base import BaseAgent
from ..models import AgentProposal, FoodOption, Signals


class RelationshipAgent(BaseAgent):
    @property
    def name(self) -> str:
        return "relationship"

    def evaluate(self, options: List[FoodOption], signals: Signals) -> AgentProposal:
        scores: Dict[str, Dict] = {}
        solo = len(signals.social.co_eaters) == 0 or signals.social.event_type == "solo"
        kid_friendly = "children" in signals.social.co_eaters or signals.social.event_type == "family_dinner"

        for opt in options:
            harmony = 1.0
            if solo:
                harmony = 1.0
            elif kid_friendly:
                harmony = 1.0 if ("kid_friendly" in opt.tags) else 0.5
            else:
                harmony = 1.0  # assume neutral if unknown

            speed = 1.0 if opt.total_minutes() <= 30 else 0.6

            breakdown = self._mk_breakdown(
                rationale="social cohesion",
                harmony=harmony,
                time_compatibility=speed,
            )
            scores[opt.id] = breakdown

        return AgentProposal(agent_name=self.name, option_scores=scores)


