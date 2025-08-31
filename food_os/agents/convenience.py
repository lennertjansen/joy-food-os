from __future__ import annotations

from typing import Dict, List

from .base import BaseAgent
from ..models import AgentProposal, FoodOption, Signals


class ConvenienceAgent(BaseAgent):
    @property
    def name(self) -> str:
        return "convenience"

    def evaluate(self, options: List[FoodOption], signals: Signals) -> AgentProposal:
        scores: Dict[str, Dict] = {}

        minutes = signals.convenience.minutes_available or 30
        at_home = signals.convenience.at_home
        for opt in options:
            time_score = 1.0 if opt.total_minutes() <= minutes else max(0.0, 1.0 - (opt.total_minutes() - minutes) / max(minutes, 1))
            location_score = 1.0
            if at_home and opt.source == opt.source.RESTAURANT:
                location_score = 0.7
            if not at_home and opt.source == opt.source.HOME:
                location_score = 0.6

            breakdown = self._mk_breakdown(
                rationale="feasibility",
                time=time_score,
                logistics=location_score,
            )
            scores[opt.id] = breakdown

        return AgentProposal(agent_name=self.name, option_scores=scores)


