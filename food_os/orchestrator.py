from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple

from .models import AgentProposal, FoodOption, Recommendation


@dataclass
class AgentWeight:
    name: str
    weight: float  # 0..1 or any non-negative; weights are normalized on use


class Orchestrator:
    """Combines proposals from domain agents into a final ranked recommendation."""

    def __init__(self, agent_weights: Iterable[AgentWeight]):
        self._weights: Dict[str, float] = {aw.name: aw.weight for aw in agent_weights}

    def _normalized_weights(self) -> Dict[str, float]:
        total = sum(self._weights.values()) or 1.0
        return {k: v / total for k, v in self._weights.items()}

    def synthesize(
        self,
        options: List[FoodOption],
        proposals: List[AgentProposal],
    ) -> Recommendation:
        weights = self._normalized_weights()
        # Map: option_id -> list of (agent_name, weighted_score)
        combined: Dict[str, float] = {opt.id: 0.0 for opt in options}
        per_agent_scores: Dict[str, Dict[str, float]] = {}

        for proposal in proposals:
            agent = proposal.agent_name
            per_agent_scores[agent] = {}
            agent_weight = weights.get(agent, 0.0)
            for option in options:
                breakdown = proposal.option_scores.get(option.id)
                score = breakdown.total() if breakdown else 0.0
                per_agent_scores[agent][option.id] = score
                combined[option.id] += agent_weight * score

        ranked: List[Tuple[FoodOption, float]] = sorted(
            ((opt, combined[opt.id]) for opt in options), key=lambda t: t[1], reverse=True
        )

        if not ranked:
            raise ValueError("No options to recommend.")

        primary_option, _ = ranked[0]
        alternatives = ranked[1:]

        synthesis_lines: List[str] = [
            f"Top choice: {primary_option.name} (score {combined[primary_option.id]:.2f}).",
            "Alternatives:" if alternatives else "",
        ]
        for opt, score in alternatives:
            synthesis_lines.append(f"- {opt.name} (score {score:.2f})")

        return Recommendation(
            primary_option=primary_option,
            alternatives=alternatives,
            synthesis="\n".join([s for s in synthesis_lines if s]),
            per_agent_scores=per_agent_scores,
        )


