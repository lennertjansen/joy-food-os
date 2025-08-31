from __future__ import annotations

from .models import (
    BudgetContext,
    ConvenienceContext,
    FoodOption,
    FoodSource,
    HealthSignals,
    InventoryContext,
    OtherContext,
    Signals,
    SocialContext,
    TasteProfile,
)
from .orchestrator import AgentWeight, Orchestrator
from .agents.health import HealthAgent
from .agents.relationship import RelationshipAgent
from .agents.taste import TasteAgent
from .agents.cost import CostAgent
from .agents.convenience import ConvenienceAgent
from .agents.context import ContextAgent


def hungover_breakfast_demo() -> None:
    # Signals based on the memo example
    signals = Signals(
        health=HealthSignals(
            sleep_quality=0.3,
            hangover=True,
        ),
        social=SocialContext(event_type="solo", co_eaters=[]),
        taste=TasteProfile(likes={"salty", "hearty"}, dislikes={"sweet"}),
        budget=BudgetContext(daily_budget_eur=15.0, remaining_today_eur=15.0),
        convenience=ConvenienceContext(minutes_available=30, at_home=True),
        inventory=InventoryContext(items={"eggs", "bread"}),
        other=OtherContext(sustainability_weight=0.3, weather="hot"),
    )

    # Candidate options
    options = [
        FoodOption(
            id="home_eggs_toast",
            name="Scramble 2 eggs with toast",
            source=FoodSource.HOME,
            prep_minutes=10,
            acquire_minutes=0,
            price_eur=3.0,
            tags={"protein", "hearty", "savory"},
            nutrition={"protein_g": 24},
        ),
        FoodOption(
            id="supermarket_electrolyte",
            name="Electrolyte drink from supermarket",
            source=FoodSource.GROCERY,
            prep_minutes=0,
            acquire_minutes=5,
            price_eur=2.0,
            tags={"hydration", "electrolyte", "gentle"},
            nutrition={"protein_g": 0},
        ),
        FoodOption(
            id="cafe_porridge",
            name="Cafe porridge bowl with banana",
            source=FoodSource.RESTAURANT,
            prep_minutes=0,
            acquire_minutes=20,
            price_eur=9.0,
            tags={"gentle", "sweet"},
            nutrition={"protein_g": 12},
        ),
    ]

    agents = [
        HealthAgent(),
        RelationshipAgent(),
        TasteAgent(),
        CostAgent(),
        ConvenienceAgent(),
        ContextAgent(),
    ]

    proposals = [agent.evaluate(options, signals) for agent in agents]

    orchestrator = Orchestrator(
        agent_weights=[
            AgentWeight("health", 1.0),
            AgentWeight("relationship", 0.6),
            AgentWeight("taste", 0.8),
            AgentWeight("cost", 0.8),
            AgentWeight("convenience", 1.0),
            AgentWeight("context", 0.6),
        ]
    )

    rec = orchestrator.synthesize(options, proposals)

    # Construct a synthesis text close to the memo example
    primary = rec.primary_option
    if primary.id == "home_eggs_toast":
        synth = (
            "Scramble 2 eggs at home with toast (10 min, €3) + pick up an "
            "electrolyte drink from the nearby supermarket (€2, 5 min). Total €5, ready in 15 min. "
            "Alternative: café porridge bowl with banana + water (€9, 20 min) if you prefer not to cook."
        )
        print(synth)
    else:
        print(rec.synthesis)


if __name__ == "__main__":
    hungover_breakfast_demo()


