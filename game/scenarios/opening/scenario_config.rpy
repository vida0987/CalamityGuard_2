init -5 python:
    OPENING_SCENARIO_CONFIG = {
        "id": "opening",
        "name": "The Last Bell",
        "description": "Thanh rủ bạn ở lại trường sau giờ học để thử một nghi thức. Bạn tỉnh dậy một mình. Hoàng hôn vẫn chưa tắt.",
        "entry_label": "opening_prologue",
        "respawn_label": "opening_placeholder",
        "enabled": True,
        "version": 7,
        "gameplay": {
            "max_rounds": 20,
            "random_hazards": {
                # An event happens every 5 rounds, in the player's current location, until the ritual is done.
                "interval": 5,
                # To add an event: register it in hazards.rpy, then put its id in a list here.
                "pools": {
                    "opening_library": ["opening_shifting_shelves"],
                    "opening_classroom_a": [
                        "opening_shadow_student",
                        "opening_chalk_figure",
                        "opening_locker_crawler",
                    ],
                    "opening_classroom_b": [
                        "opening_blotted_girl",
                        "opening_hallucination_voice",
                        "opening_hallucination_board",
                        "opening_hallucination_bell",
                    ],
                },
                "default_pool": ["opening_breath"],
                "disabled_when": {"temporary_state": {"opening_ritual_completed": True}},
            },
            "initial_location": "opening_location",
            "initial_hp": 5,
            "initial_max_hp": 5,
            "initial_stats": {
                "knowledge": 5,
                "strength": 4,
                "willpower": 5,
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

    if "SCENARIO_REGISTRY" not in globals():
        SCENARIO_REGISTRY = {}

    SCENARIO_REGISTRY["opening"] = OPENING_SCENARIO_CONFIG
