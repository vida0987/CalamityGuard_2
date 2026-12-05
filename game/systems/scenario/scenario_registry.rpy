init -10 python:
    SCENARIO_REGISTRY = {
        "opening": {
            "id": "opening",
            "name": "Opening Scenario",
            "description": "Placeholder scenario entry for the foundation build.",
            "entry_label": "opening_placeholder",
            "enabled": True,
            "version": 1,
        }
    }

init -10 python:
    def get_scenario(scenario_id):
        return SCENARIO_REGISTRY.get(scenario_id)

    def scenario_exists(scenario_id):
        return scenario_id in SCENARIO_REGISTRY

    def scenario_enabled(scenario_id):
        scenario = get_scenario(scenario_id)
        return bool(scenario and scenario["enabled"])

    def get_enabled_scenarios():
        return [scenario for scenario in SCENARIO_REGISTRY.values() if scenario["enabled"]]
