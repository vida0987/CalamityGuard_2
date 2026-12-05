init -5 python:
    OPENING_SCENARIO_CONFIG = {
        "id": "opening",
        "name": "Opening Scenario",
        "description": "Placeholder opening scenario using shared gameplay systems.",
        "entry_label": "opening_placeholder",
        "enabled": True,
        "version": 1,
    }

    if "SCENARIO_REGISTRY" not in globals():
        SCENARIO_REGISTRY = {}

    SCENARIO_REGISTRY["opening"] = OPENING_SCENARIO_CONFIG
