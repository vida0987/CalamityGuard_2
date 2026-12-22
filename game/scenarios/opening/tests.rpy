init 0 python:
    register_stat_test("opening_remember_opening_test", {
        "type": "willpower",
        "difficulty": 9,
        "success_result": "opening_memory_recovered",
        "failure_result": "opening_memory_unclear",
    })
    register_stat_test("opening_strength_training_test", {
        "type": "strength",
        "difficulty": 7,
        "success_result": "strength_training_passed",
        "failure_result": "strength_training_failed",
    })
    register_stat_test("opening_fragment_2_test", {
        "type": "knowledge",
        "difficulty": 10,
        "success_result": "fragment_2_found",
        "failure_result": "fragment_2_missed",
    })
    register_stat_test("opening_fragment_3_test", {
        "type": "strength",
        "difficulty": 9,
        "success_result": "fragment_3_found",
        "failure_result": "fragment_3_not_broken",
    })
    register_stat_test("opening_fragment_1_test", {
        "type": "willpower",
        "difficulty": 10,
        "success_result": "fragment_1_found",
        "failure_result": "fragment_1_not_found",
    })
