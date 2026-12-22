init -5 python:
    OPENING_SCENARIO_CONFIG = {
        "id": "opening",
        "name": "The Last Bell",
        "description": "Khám phá trường học trong 30 round, tìm ba mảnh giấy và hoàn thành nghi thức để thoát.",
        "entry_label": "opening_placeholder",
        "enabled": True,
        "version": 3,
        "gameplay": {
            "max_rounds": 30,
            "death_reason_texts": {
                "gate_before_ritual": "Bạn chạy ra cổng trước khi hoàn thành nghi thức. Nữ sinh ma đã bắt được bạn.",
            },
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

    if "SCENARIO_REGISTRY" not in globals():
        SCENARIO_REGISTRY = {}

    SCENARIO_REGISTRY["opening"] = OPENING_SCENARIO_CONFIG
