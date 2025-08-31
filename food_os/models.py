from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional, Set, Tuple


class FoodSource(str, Enum):
    HOME = "home"
    RESTAURANT = "restaurant"
    GROCERY = "grocery"


@dataclass
class HealthSignals:
    age_years: Optional[int] = None
    sex: Optional[str] = None  # "male" | "female" | "other"
    body_weight_kg: Optional[float] = None
    goal: Optional[str] = None  # "gain" | "lose" | "maintain"

    sleep_quality: Optional[float] = None  # 0..1
    hrv_score: Optional[float] = None  # 0..1
    steps_today: Optional[int] = None
    workout_planned: Optional[str] = None  # e.g., "long_run", "rest"
    glucose_low: bool = False
    fatigue: bool = False
    menstrual_phase: Optional[str] = None
    hangover: bool = False


@dataclass
class SocialContext:
    co_eaters: List[str] = field(default_factory=list)
    event_type: Optional[str] = None  # e.g., "family_dinner", "date_night", "solo"


@dataclass
class TasteProfile:
    likes: Set[str] = field(default_factory=set)  # e.g., {"salty", "spicy"}
    dislikes: Set[str] = field(default_factory=set)  # e.g., {"quinoa"}


@dataclass
class BudgetContext:
    daily_budget_eur: Optional[float] = None
    remaining_today_eur: Optional[float] = None


@dataclass
class ConvenienceContext:
    minutes_available: Optional[int] = None
    at_home: bool = True


@dataclass
class InventoryContext:
    items: Set[str] = field(default_factory=set)  # e.g., {"eggs", "bread"}


@dataclass
class OtherContext:
    dietary_constraints: Set[str] = field(default_factory=set)  # e.g., {"vegan", "halal"}
    sustainability_weight: float = 0.0  # 0..1
    weather: Optional[str] = None  # e.g., "hot", "cold"
    mood: Optional[str] = None


@dataclass
class Signals:
    health: HealthSignals = field(default_factory=HealthSignals)
    social: SocialContext = field(default_factory=SocialContext)
    taste: TasteProfile = field(default_factory=TasteProfile)
    budget: BudgetContext = field(default_factory=BudgetContext)
    convenience: ConvenienceContext = field(default_factory=ConvenienceContext)
    inventory: InventoryContext = field(default_factory=InventoryContext)
    other: OtherContext = field(default_factory=OtherContext)


@dataclass
class FoodOption:
    id: str
    name: str
    source: FoodSource
    prep_minutes: int = 0
    acquire_minutes: int = 0
    price_eur: float = 0.0
    tags: Set[str] = field(default_factory=set)  # e.g., {"protein", "hydration", "salty"}
    nutrition: Dict[str, float] = field(default_factory=dict)  # e.g., {"protein_g": 25}

    def total_minutes(self) -> int:
        return self.prep_minutes + self.acquire_minutes


@dataclass
class ValueBreakdown:
    components: Dict[str, float] = field(default_factory=dict)  # sub-scores 0..1
    rationale: str = ""

    def total(self) -> float:
        if not self.components:
            return 0.0
        return sum(self.components.values()) / len(self.components)


@dataclass
class AgentProposal:
    agent_name: str
    option_scores: Dict[str, ValueBreakdown]  # option_id -> breakdown


@dataclass
class Recommendation:
    primary_option: FoodOption
    alternatives: List[Tuple[FoodOption, float]]  # (option, combined_score)
    synthesis: str
    per_agent_scores: Dict[str, Dict[str, float]]  # agent -> option_id -> total score (0..1)


