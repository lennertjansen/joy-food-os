## Food OS (prototype)

A minimal, runnable Python scaffold for the "Agentic AI food decision companion" described in the memo. It models six domain agents (Health, Relationship, Taste, Cost, Convenience, Context) and an orchestrator that negotiates multi-objective recommendations.

### Quickstart

```bash
python -m food_os.demo
```

Expected output mirrors the memo's hungover breakfast scenario, suggesting eggs + toast at home plus an electrolyte drink, with a cafe porridge alternative.

### Structure

- `food_os/models.py`: Core dataclasses for signals, options, proposals, and recommendations
- `food_os/agents/`: Base agent and six domain agents with heuristic scoring
- `food_os/orchestrator.py`: Weighted aggregation of per-agent proposals
- `food_os/demo.py`: Hungover breakfast example

### Notes

- This is a prototype with simple heuristics, intended to be replaced by learned models and richer constraints (calendar, inventory syncing, loyalty APIs, etc.).
- Extend `FoodOption.tags` and `nutrition` to integrate real data sources (recipes, restaurants, promotions).
- The orchestrator uses normalized weights; tune per persona or context.


