"""Food OS: Multi-agent framework for personalized food decisions.

This package provides:
- Core data models describing user signals, food options, and agent proposals
- Domain-specific agents for health, relationships, taste, cost, convenience, and context
- An orchestrator that negotiates agent proposals to produce final recommendations

See `food_os.demo` for a runnable example aligned with the memo's hungover breakfast scenario.
"""

__all__ = [
    "models",
    "orchestrator",
]


