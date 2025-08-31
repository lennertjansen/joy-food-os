from __future__ import annotations

from typing import Dict, List

from .base import BaseAgent
from ..models import AgentProposal, FoodOption, Signals


class CostAgent(BaseAgent):
    @property
    def name(self) -> str:
        return "cost"

    def evaluate(self, options: List[FoodOption], signals: Signals) -> AgentProposal:
        scores: Dict[str, Dict] = {}

        budget = signals.budget.remaining_today_eur or signals.budget.daily_budget_eur or 20.0
        for opt in options:
            price_score = 1.0 if opt.price_eur <= budget else max(0.0, 1.0 - (opt.price_eur - budget) / max(budget, 1.0))
            value_for_money = 0.0
            protein = opt.nutrition.get("protein_g", 0.0)
            if opt.price_eur > 0:
                value_for_money = min(1.0, (protein / opt.price_eur) / 3.0)  # heuristic scaling

            breakdown = self._mk_breakdown(
                rationale="budget alignment",
                affordability=price_score,
                value=value_for_money,
            )
            scores[opt.id] = breakdown

        return AgentProposal(agent_name=self.name, option_scores=scores)


