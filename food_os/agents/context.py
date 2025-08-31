from __future__ import annotations

from typing import Dict, List

from .base import BaseAgent
from ..models import AgentProposal, FoodOption, Signals


class ContextAgent(BaseAgent):
    @property
    def name(self) -> str:
        return "context"

    def evaluate(self, options: List[FoodOption], signals: Signals) -> AgentProposal:
        scores: Dict[str, Dict] = {}
        constraints = signals.other.dietary_constraints
        sustain = signals.other.sustainability_weight
        hot = signals.other.weather == "hot"

        for opt in options:
            constraints_ok = 1.0
            if constraints:
                # If any constraint tag is missing, penalize
                if any(c in {"vegan", "halal", "kosher"} for c in constraints):
                    # assume options are tagged appropriately; if constraint set and tag missing -> lower
                    if not any(c in opt.tags for c in constraints):
                        constraints_ok = 0.0

            sustainability = 0.8 if sustain > 0 and "plant_forward" in opt.tags else 0.5
            hydration_bias = 1.0 if hot and ("hydration" in opt.tags or "electrolyte" in opt.tags) else 0.6

            breakdown = self._mk_breakdown(
                rationale="context modifiers",
                constraints=constraints_ok,
                sustainability=sustainability,
                weather=hydration_bias,
            )
            scores[opt.id] = breakdown

        return AgentProposal(agent_name=self.name, option_scores=scores)


