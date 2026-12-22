init 0 python:
    register_stat_test("opening_prologue_test", {
        "type": "willpower",
        "difficulty": 5,
        "success_result": "coin_held",
        "failure_result": "coin_slipped",
    })
    register_stat_test("opening_remember_opening_test", {
        "type": "willpower",
        "difficulty": 4,
        "success_result": "opening_memory_recovered",
        "failure_result": "opening_memory_unclear",
    })
    register_stat_test("opening_fragment_2_test", {
        "type": "knowledge",
        "difficulty": 6,
        "bonuses": [{
            "value": 2,
            "label": "Tài liệu nghi thức",
            "conditions": {"permanent_progress": ["lore", "ritual_instruction"]},
        }],
        "hint": "Bạn không còn nhớ rõ tờ giấy trông thế nào.",
        "success_result": "fragment_2_found",
        "failure_result": "fragment_2_missed",
    })
    register_stat_test("opening_fragment_3_test", {
        "type": "strength",
        "difficulty": 5,
        "success_result": "fragment_3_found",
        "failure_result": "fragment_3_not_broken",
    })
    register_stat_test("opening_fragment_1_test", {
        "type": "willpower",
        "difficulty": 6,
        "bonuses": [{
            "value": 2,
            "label": "Ký ức về nghi thức",
            "conditions": {"permanent_progress": ["memories", "ritual_invitation"]},
        }],
        "hint": "Có chuyện gì đó đã xảy ra sau khi đèn tắt, ở phòng học ban đầu.",
        "success_result": "fragment_1_found",
        "failure_result": "fragment_1_not_found",
    })
