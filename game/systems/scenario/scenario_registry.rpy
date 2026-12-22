init -10 python:
    SCENARIO_REGISTRY = {
        "opening": {
            "id": "opening",
            "name": "Opening Scenario",
            "description": "Placeholder scenario entry for the foundation build.",
            "entry_label": "opening_placeholder",
            "enabled": True,
            "version": 1,
            "gameplay": {
                "max_rounds": 30,
                "initial_location": "opening_location",
                "initial_hp": 100,
                "initial_max_hp": 100,
                "initial_stats": {
                    "knowledge": 12,
                    "strength": 8,
                    "willpower": 10,
                },
                "initial_inventory": [
                    {"id": "handkerchief", "quantity": 1},
                    {"id": "ritual_coin", "quantity": 1},
                ],
                "temporary_store_variables": [
                    "clue_found",
                    "test_result",
                    "drawn_card_names",
                    "effect_summary",
                    "location_data",
                    "location_intro",
                    "location_intro_pages",
                    "action",
                    "interaction_owner",
                    "action_succeeded",
                    "action_cancelled",
                    "action_message",
                    "pickup_item",
                    "round_token",
                    "event_data",
                    "event_owns_interaction",
                    "event_result_text",
                ],
            },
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
