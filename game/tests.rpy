init python:
    def run_opening_full_flow_test():
        global current_location_id
        global current_scenario_id
        global death_count
        global death_state
        global permanent_progress
        global scenario_initial_states

        scenario_states.pop("opening", None)
        scenario_initial_states = {}
        permanent_progress = {
            "memories": [],
            "lore": [],
            "documents": [],
        }
        death_count = 0
        death_state = {"dead": False, "reason": None}

        assert start_scenario("opening")
        assert current_scenario_id == "opening"
        assert capture_initial_state("opening") is not None
        assert get_max_rounds() == 30
        assert get_remaining_rounds() == 30
        assert get_hp() == 100
        assert "spirit" not in player_stats
        assert has_item("ritual_coin")
        assert has_item("handkerchief")
        assert not has_item("ritual_fragment_1")
        assert not has_item("ritual_fragment_classroom_b")
        assert get_opening_ritual_fragment_count() == 0
        assert not can_complete_opening_ritual()

        assert enter_location("opening_location")
        assert not has_item("pen")

        assert advance_round("opening_test_round_0") == 29
        assert advance_round("opening_test_round_0") == 29
        assert advance_round("opening_test_round_1") == 28
        assert advance_round("opening_test_round_2") == 27
        assert "opening_find_fragment_2" in get_location("opening_library")["actions"]
        assert "opening_break_fragment_3" in get_location("opening_classroom_a")["actions"]
        assert "opening_recover_fragment_1" in get_location("opening_classroom_b")["actions"]
        assert "opening_complete_ritual" in get_location("opening_location")["actions"]

        for location in LOCATION_REGISTRY.values():
            for action_id in location.get("actions", []):
                action = get_action(action_id)
                assert action is not None, "Missing action: " + action_id
                if action.get("type") == "custom":
                    assert renpy.has_label(action.get("handler_label"))

        assert not add_item("invalid_item_id")
        assert get_stat_test("opening_fragment_1_test")["type"] == "willpower"
        assert run_stat_test("opening_fragment_2_test")["valid"]
        assert run_stat_test("opening_fragment_3_test")["valid"]
        assert add_item("ritual_fragment_classroom_b")
        assert add_item("ritual_fragment_library")
        assert add_item("ritual_fragment_classroom_a")
        assert get_opening_ritual_fragment_count() == 3
        assert can_complete_opening_ritual()
        assert is_action_available(get_action("opening_complete_ritual"))
        assert not is_action_available(get_action("opening_escape_school"))
        assert mark_opening_ritual_completed()
        assert is_action_available(get_action("opening_escape_school"))
        ensure_scenario_state("opening")["temporary"].pop("opening_ritual_completed")

        assert trigger_death("gate_before_ritual")
        assert get_death_reason() == "gate_before_ritual"
        assert get_death_count() == 1
        check_death_conditions()
        assert get_death_count() == 1
        assert respawn_character()
        assert not is_dead()
        assert get_death_count() == 1
        assert current_location_id == "opening_location"
        assert get_remaining_rounds() == 30
        assert get_hp() == 100
        assert has_item("ritual_coin")
        assert get_opening_ritual_fragment_count() == 0

        for round_number in range(30):
            advance_round("opening_expiry_%d" % round_number)
        assert is_dead()
        assert get_death_reason() == "time_expired"
        assert get_death_count() == 2
        assert respawn_character()
        assert get_remaining_rounds() == 30
        assert current_location_id == "opening_location"
        return True

testsuite default:
    testcase opening_full_flow:
        description "Exercises scenario startup, items, rounds, tests, death, respawn, and ritual gating."
        assert eval run_opening_full_flow_test()

    testcase opening_intro_navigation:
        description "Starting a scenario and continuing its intro must stay in gameplay."
        $ _test.timeout = 30.0
        advance until screen "main_menu"
        click "Start Project Foundation"
        advance until screen "scenario_selection"
        click "Start"
        advance until screen "location_intro_screen"
        click id "location_intro_continue"
        assert eval current_scenario_id == "opening"
        assert eval renpy.get_screen("location_intro_screen") is None
        assert eval renpy.get_screen("scenario_selection") is None
        assert eval renpy.get_screen("main_menu") is None

    testcase location_intro_back_navigation:
        description "Back changes the intro page without exposing the main menu."
        $ _test.timeout = 20.0
        $ location_intro_page = 1
        $ renpy.show_screen("location_intro_screen", "Test location", ["First page", "Second page"], True)
        advance until screen "location_intro_screen"
        click id "location_intro_back"
        assert eval location_intro_page == 0
        assert eval renpy.get_screen("location_intro_screen") is not None
        assert eval renpy.get_screen("main_menu") is None
        click "Next →"
        click id "location_intro_continue"
        assert eval renpy.get_screen("location_intro_screen") is None
        assert eval renpy.get_screen("main_menu") is None
