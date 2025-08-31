from __future__ import annotations

from typing import Dict, List

from .base import BaseAgent
from ..models import AgentProposal, FoodOption, Signals


class HealthAgent(BaseAgent):
    @property
    def name(self) -> str:
        return "health"

    def evaluate(self, options: List[FoodOption], signals: Signals) -> AgentProposal:
        scores: Dict[str, Dict] = {}
        need_recovery = (signals.health.sleep_quality or 0) < 0.4 or signals.health.hangover
        need_electrolytes = signals.health.hangover or signals.other.weather == "hot"
        need_protein = True

        for opt in options:
            protein = opt.nutrition.get("protein_g", 0.0)
            hydration = 1.0 if ("hydration" in opt.tags or "electrolyte" in opt.tags) else 0.0

            protein_score = min(1.0, protein / 30.0) if need_protein else min(1.0, protein / 20.0)
            hydration_score = 1.0 if need_electrolytes and hydration > 0 else 0.2 if hydration > 0 else 0.0
            gentleness = 1.0 if ("gentle" in opt.tags or "low_fiber" in opt.tags) else 0.6

            rationale = []
            if need_recovery:
                rationale.append("recovery day")
            if need_electrolytes:
                rationale.append("electrolytes needed")

            breakdown = self._mk_breakdown(
                rationale=", ".join(rationale) or "general health alignment",
                protein=protein_score,
                hydration=hydration_score,
                gentleness=gentleness,
            )
            scores[opt.id] = breakdown

        return AgentProposal(agent_name=self.name, option_scores=scores)


