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
        assert get_max_rounds() == 20
        assert get_remaining_rounds() == 20
        assert get_hp() == 5
        assert "spirit" not in player_stats
        assert has_item("ritual_coin")
        assert has_item("handkerchief")
        assert not has_item("ritual_fragment_1")
        assert not has_item("ritual_fragment_classroom_b")
        assert get_opening_ritual_fragment_count() == 0
        assert not can_complete_opening_ritual()

        assert enter_location("opening_location")
        assert not has_item("pen")

        assert advance_round("opening_test_round_0") == 19
        assert advance_round("opening_test_round_0") == 19
        assert advance_round("opening_test_round_1") == 18
        assert advance_round("opening_test_round_2") == 17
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

        assert not trigger_death("gate_before_ritual")
        assert trigger_death("hp_depleted")
        assert get_death_reason() == "hp_depleted"
        assert get_death_count() == 1
        check_death_conditions()
        assert get_death_count() == 1
        assert respawn_character()
        assert not is_dead()
        assert get_death_count() == 1
        assert current_location_id == "opening_location"
        assert get_remaining_rounds() == 20
        assert get_hp() == 5
        assert has_item("ritual_coin")
        assert get_opening_ritual_fragment_count() == 0

        for round_number in range(20):
            advance_round("opening_expiry_%d" % round_number)
        assert is_dead()
        assert get_death_reason() == "time_expired"
        assert get_death_count() == 2
        assert respawn_character()
        assert get_remaining_rounds() == 20
        assert current_location_id == "opening_location"
        return True

    def run_opening_replay_test():
        global death_count

        scenario_states.pop("opening", None)
        assert start_scenario("opening")
        for item_id in OPENING_RITUAL_FRAGMENT_IDS:
            assert add_item(item_id)
        assert increase_stat("strength", 1)
        assert advance_round("opening_replay_round")
        assert mark_opening_ritual_completed()
        mark_permanent_progress("documents", "fragment_library")
        death_count = 3
        assert end_scenario("opening")
        assert check_scenario_status("opening") == "completed"

        assert start_scenario("opening")
        assert check_scenario_status("opening") == "in_progress"
        assert not is_opening_ritual_completed()
        assert get_opening_ritual_fragment_count() == 0
        assert has_item("ritual_coin")
        assert not is_action_available(get_action("opening_escape_school"))
        assert get_remaining_rounds() == get_max_rounds()
        assert get_stat("strength") == 4
        assert not has_permanent_progress("documents", "fragment_library")
        assert get_death_count() == 3
        return True

    def run_opening_clue_independence_test():
        scenario_states.pop("opening", None)
        permanent_progress["lore"] = []
        assert start_scenario("opening")
        assert collect_clue("guard_log_sighting")
        assert is_action_available(get_action("opening_read_urban_legend"))
        assert collect_clue("student_urban_legend")
        assert not is_action_available(get_action("opening_read_urban_legend"))
        assert len(get_journal_entries()) == 2
        return True

    def run_opening_clue_bonus_test():
        scenario_states.pop("opening", None)
        permanent_progress["lore"] = []
        permanent_progress["memories"] = []
        assert start_scenario("opening")

        library = get_action("opening_find_fragment_2")
        assert get_action_test_requirement(library)["bonus_text"] == ""
        assert get_action_test_requirement(library)["hint"]
        assert run_stat_test("opening_fragment_2_test")["clue_bonuses"] == []
        assert collect_clue("ritual_instruction")
        assert get_action_test_requirement(library)["bonus_text"] == " +2 (Tài liệu nghi thức)"
        assert not get_action_test_requirement(library)["hint"]
        result = run_stat_test("opening_fragment_2_test")
        assert result["final_score"] == 5 + 2 + result["total_modifier"]
        assert "Tài liệu nghi thức" in describe_test_score(result)

        assert not get_active_test_bonuses(get_stat_test("opening_fragment_1_test"))
        mark_permanent_progress("memories", "ritual_invitation")
        assert len(get_active_test_bonuses(get_stat_test("opening_fragment_1_test"))) == 1

        assert add_item("crowbar")
        assert get_effective_character_stats("player")["strength"] == 6
        for action in ACTION_REGISTRY.values():
            assert action["consumes_round"], action["id"]
        return True

    def run_opening_hazard_test():
        scenario_states.pop("opening", None)
        assert start_scenario("opening")
        assert reset_time() and set_hp(5)
        state = get_opening_temporary_state()

        pools = get_hazard_config()["pools"]
        for location_id in LOCATION_REGISTRY:
            for hazard_id in get_hazard_pool(location_id):
                hazard = get_hazard(hazard_id)
                assert hazard["title"], hazard_id
                if hazard["type"] == "monster":
                    monster = get_monster(hazard["monster_id"])
                    for test_id in (monster["test_id"], monster["push_test_id"]):
                        assert get_stat_test(test_id)["type"] == "strength", hazard_id
                    assert location_id == "opening_classroom_a"
                elif hazard["type"] == "test":
                    expected = {"opening_library": "knowledge", "opening_classroom_b": "willpower"}
                    assert get_stat_test(hazard["test_id"])["type"] == expected[location_id], hazard_id
                else:
                    assert hazard["type"] == "direct" and location_id not in pools, hazard_id

        begin_hazard_timer()
        assert state["next_hazard_round"] == 5
        for round_number in range(4):
            advance_round("hazard_%d" % round_number)
            assert not is_hazard_due()
        advance_round("hazard_4")
        assert is_hazard_due()

        assert enter_location("opening_classroom_a")
        monsters = pools["opening_classroom_a"]
        assert sorted(draw_random_hazard() for hazard_id in monsters) == sorted(monsters)
        # Pushed monsters leave their room and wait in the new one; dead ones never return.
        state["moved_hazards"] = {monsters[0]: "opening_library"}
        state["defeated_hazards"] = [monsters[1]]
        assert all(draw_random_hazard() == monsters[2] for repeat in range(5))
        assert enter_location("opening_library")
        assert draw_random_hazard() == monsters[0]
        state["defeated_hazards"] = list(monsters)
        assert draw_random_hazard() == "opening_shifting_shelves"
        assert enter_location("opening_classroom_a")
        assert draw_random_hazard() is None
        for key in ("moved_hazards", "defeated_hazards", "used_hazards"):
            state.pop(key)
        assert enter_location("opening_location")
        assert draw_random_hazard() == "opening_breath"
        state.pop("used_hazards")
        mark_opening_ritual_completed()
        assert not is_hazard_due()
        state.pop("opening_ritual_completed")

        assert [weapon["damage"] for weapon in get_weapons()] == [1]
        assert add_item("guard_club") and add_item("crowbar")
        assert [(w["damage"], w["hit_bonus"]) for w in get_weapons()] == [(2, 1), (3, 0)]
        assert get_fight_strength() == 4

        # The rat waits in the lab until it is dead or elsewhere, and leaves once the ritual is done.
        assert get_waiting_monster() is None
        assert enter_location("opening_lab")
        assert get_waiting_monster() == "opening_night_rat"
        state["moved_hazards"] = {"opening_night_rat": "opening_infirmary"}
        assert get_waiting_monster() is None
        state["moved_hazards"] = {"opening_night_rat": "opening_lab"}
        assert get_waiting_monster() == "opening_night_rat"
        state["defeated_hazards"] = ["opening_night_rat"]
        assert get_waiting_monster() is None
        state.pop("defeated_hazards")
        state.pop("moved_hazards")
        mark_opening_ritual_completed()
        assert get_waiting_monster() is None
        state.pop("opening_ritual_completed")
        assert enter_location("opening_location")

        assert add_item("bandage") and take_damage(1) == 1
        assert use_item("bandage") and get_hp() == 5 and not has_item("bandage")

        assert add_item("healing_medicine", 2)
        assert not use_item("healing_medicine")
        assert take_damage(2) == 2
        assert use_item("healing_medicine") and get_hp() == 4
        assert use_item("healing_medicine") and get_hp() == 5
        assert not has_item("healing_medicine")
        assert reset_time()
        return True

    def get_items_error(source):
        try:
            parse_items(source, "x.json")
        except Exception as error:
            return str(error)
        return None

    def get_cards_error(source):
        try:
            parse_test_cards(source, "x.json")
        except Exception as error:
            return str(error)
        return None

    def set_up_event_test(card_id, monster_id=None, items=()):
        # A fixed card makes the result predictable. The event is due after the next action;
        # a monster is placed in the current room the same way as one that was pushed there.
        global test_card_pool
        test_card_pool = {card_id: 1}
        profile = get_character_profile("player")
        profile["items"] = [entry for entry in profile["items"] if entry["id"] not in ("guard_club", "crowbar", "acid_bottle")]
        for item_id in items:
            add_item(item_id)
        reset_time()
        set_hp(5)
        state = get_opening_temporary_state()
        for key in ("defeated_hazards", "monster_health", "used_hazards"):
            state.pop(key, None)
        state["next_hazard_round"] = 1
        state["moved_hazards"] = {monster_id: current_location_id} if monster_id else {}
        scenario_states["opening"]["completed_actions"] = []

testsuite default:
    testcase opening_full_flow:
        description "Exercises scenario startup, items, rounds, tests, death, respawn, and ritual gating."
        assert eval run_opening_full_flow_test()

    testcase opening_replay_after_ending:
        description "Starting a completed scenario again must begin a fresh run."
        assert eval run_opening_replay_test()

    testcase opening_clue_independence:
        description "The guard log must not hide the library's urban legend."
        assert eval run_opening_clue_independence_test()

    testcase opening_clue_bonuses:
        description "Clues and the crowbar must improve tests, and every action costs a round."
        assert eval run_opening_clue_bonus_test()

    testcase opening_hazards:
        description "Hazard timing, weapons and medicine."
        assert eval run_opening_hazard_test()

    testcase opening_intro_navigation:
        description "Starting a scenario and continuing its intro must stay in gameplay."
        $ _test.timeout = 30.0
        $ persistent.opening_prologue_seen = False
        advance until screen "main_menu"
        click "Start Project Foundation"
        advance until screen "scenario_selection"
        click "Start"
        advance until screen "test_tutorial_screen"
        click "Tiếp theo"
        click "Đã hiểu"
        advance until screen "choice"
        assert eval renpy.showing("thanh")
        click "Giữ chặt đồng xu"
        advance until eval renpy.showing("thanh scared")
        advance until screen "location_intro_screen"
        assert eval persistent.opening_prologue_seen
        assert eval renpy.get_attributes("bg") == ("opening_classroom",)
        assert eval get_remaining_rounds() == get_max_rounds()
        click id "location_intro_window"
        assert eval current_scenario_id == "opening"
        assert eval renpy.get_screen("location_intro_screen") is None
        assert eval renpy.get_screen("scenario_selection") is None
        assert eval renpy.get_screen("main_menu") is None

    testcase location_intro_pages:
        description "Each click shows the next page of the description, and the last click closes it."
        $ _test.timeout = 20.0
        $ location_intro_page = 0
        $ renpy.show_screen("location_intro_screen", "Test location", ["First page", "Second page"])
        $ renpy.restart_interaction()
        advance until screen "location_intro_screen"
        click pos (900, 300)
        pause 0.2
        assert eval location_intro_page == 1
        assert eval renpy.get_screen("location_intro_screen") is not None
        click id "location_intro_window"
        pause 0.2
        assert eval renpy.get_screen("location_intro_screen") is None
        assert eval renpy.get_screen("main_menu") is None

    testcase look_around_is_free:
        description "Looking around shows the description again without using a round or causing an event."
        $ _test.timeout = 10.0
        $ set_up_event_test("auto_success", "opening_locker_crawler")
        $ get_opening_temporary_state()["moved_hazards"] = {}
        $ rounds_before = get_remaining_rounds()
        assert eval renpy.get_screen("location_intro_screen") is None
        click "ACTIONS"
        click "Nhìn quanh"
        pause 0.2
        assert eval renpy.get_screen("action_menu") is None
        assert eval renpy.get_displayable("location_intro_screen", "location_intro_window") is not None
        assert eval get_remaining_rounds() == rounds_before
        assert eval active_interaction is None
        # Buttons still work while the description is open, and it is not opened twice.
        click "ACTIONS"
        click "Nhìn quanh"
        pause 0.2
        assert eval renpy.get_displayable("location_intro_screen", "location_intro_window") is not None
        click pos (900, 300)
        pause 0.2
        assert eval renpy.get_screen("location_intro_screen") is None
        assert eval renpy.get_screen("event_window") is None
        assert eval get_remaining_rounds() == rounds_before
        assert eval renpy.get_statement_name() == "pause"
        $ get_opening_temporary_state().pop("next_hazard_round")
        $ reset_test_card_pool()

    testcase test_help_navigation:
        description "The test guide can be reopened from the HUD."
        $ _test.timeout = 10.0
        click "HELP"
        advance until screen "test_tutorial_screen"
        click "Tiếp theo"
        click "Đã hiểu"
        assert eval renpy.get_screen("test_tutorial_screen") is None

    testcase location_backgrounds:
        description "Every location has its own background file, and moving there shows it."
        $ _test.timeout = 10.0
        python:
            for location_id, location in LOCATION_REGISTRY.items():
                assert renpy.loadable("assets/images/backgrounds/%s_bg.png" % location["background"]), location_id
        click "MAP"
        click "Thư viện"
        click id "location_intro_window"
        assert eval renpy.get_attributes("bg") == ("opening_library",)
        click "MAP"
        click "Phòng học ban đầu"
        click id "location_intro_window"
        assert eval renpy.get_attributes("bg") == ("opening_classroom",)

    testcase school_map:
        description "Every room is on the map, links work both ways, and only linked rooms can be clicked."
        $ _test.timeout = 10.0
        $ set_up_event_test("auto_success")
        $ get_opening_temporary_state()["next_hazard_round"] = 9
        assert eval renpy.loadable("assets/images/ui/map/school_map.png")
        assert eval [i for i, l in LOCATION_REGISTRY.items() if not renpy.loadable("assets/images/ui/map/" + l.get("map_icon", "") + ".svg") or "map_pos" not in l] == []
        assert eval [(a, b) for a in LOCATION_REGISTRY for b in get_location_navigation(a) if a not in get_location_navigation(b)] == []
        assert eval len(get_map_edges()) == 19
        click "MAP"
        click "Thư viện"
        click id "location_intro_window"
        click "MAP"
        advance until screen "location_screen"
        assert eval "opening_gate" not in get_location_navigation()
        click "×"
        assert eval renpy.get_screen("location_screen") is None
        assert eval current_location_id == "opening_library"
        assert eval get_remaining_rounds() == 19
        click "MAP"
        click "Phòng học ban đầu"
        click id "location_intro_window"

    testcase map_hides_location_intro:
        description "The room description disappears while the map is open and returns however the map is closed."
        $ _test.timeout = 10.0
        $ set_up_event_test("auto_success")
        $ get_opening_temporary_state()["next_hazard_round"] = 9
        click "MAP"
        click "Cổng trường"
        advance until screen "location_intro_screen"
        pause 0.2
        assert eval renpy.get_displayable("location_intro_screen", "location_intro_window") is not None
        click "MAP"
        pause 0.2
        assert eval renpy.get_screen("location_screen") is not None
        assert eval renpy.get_displayable("location_intro_screen", "location_intro_window") is None
        click "×"
        pause 0.2
        assert eval renpy.get_screen("location_screen") is None
        assert eval renpy.get_displayable("location_intro_screen", "location_intro_window") is not None
        click "MAP"
        pause 0.2
        assert eval renpy.get_displayable("location_intro_screen", "location_intro_window") is None
        keysym "K_ESCAPE"
        pause 0.2
        assert eval renpy.get_screen("location_screen") is None
        assert eval renpy.get_displayable("location_intro_screen", "location_intro_window") is not None
        click "MAP"
        click "Phòng bảo vệ"
        pause 0.5
        assert eval current_location_id == "opening_guard"
        assert eval renpy.get_displayable("location_intro_screen", "location_intro_window") is not None
        click id "location_intro_window"
        pause 0.5
        assert eval renpy.get_screen("location_intro_screen") is None
        assert eval renpy.get_screen("say") is None
        assert eval renpy.get_statement_name() == "pause"
        assert eval get_remaining_rounds() == 18
        # Leaving the gate and coming back with every description still open shows the barrier once.
        click "MAP"
        click "Cổng trường"
        pause 0.5
        click "MAP"
        click "Phòng bảo vệ"
        pause 0.5
        click "MAP"
        click "Cổng trường"
        pause 0.5
        click id "location_intro_window"
        pause 0.5
        assert eval renpy.get_screen("say") is not None
        advance until eval renpy.get_statement_name() == "pause"
        assert eval current_location_id == "opening_gate"
        assert eval get_opening_temporary_state()["barrier_seen"]
        assert eval not any("Màn chắn vẫn ở đó" in entry.what for entry in _history_list[-4:])
        assert eval get_remaining_rounds() == 15
        click "MAP"
        click "Phòng học ban đầu"
        click id "location_intro_window"

    testcase items_file:
        description "Items come from items.json, each with its picture, and mistakes in the file are reported."
        assert eval len(ITEM_REGISTRY) == 10
        assert eval [i for i, d in ITEM_REGISTRY.items() if not renpy.loadable(d["image"])] == []
        assert eval get_item("crowbar")["weapon"] == {"damage": 3, "hit_bonus": 0}
        assert eval get_items_error('{"a": {"name": "A"}}') == "x.json: vật phẩm 'a' thiếu 'description'."
        assert eval "dòng 1" in get_items_error('{"a": }')
        assert eval "hai lần" in get_items_error('{"a": {}, "a": {}}')
        assert eval "mục lạ" in get_items_error('{"a": {"name": "A", "description": "A", "image": "a.png", "item_type": "passive", "dmg": 1}}')

    testcase inventory_through_ui:
        description "Items can be chosen in the bag, and medicine is used from it."
        $ _test.timeout = 10.0
        $ set_up_event_test("auto_success", items=("guard_club", "crowbar", "acid_bottle"))
        $ add_item("bandage")
        $ add_item("healing_medicine", 2)
        $ set_hp(3)
        click "INVENTORY"
        click id "bag_crowbar"
        pause 0.2
        assert eval renpy.get_displayable("inventory_screen", "bag_use") is None
        click id "bag_bandage"
        click id "bag_use"
        pause 0.2
        assert eval get_hp() == 4
        assert eval not has_item("bandage")
        click id "bag_healing_medicine"
        click id "bag_use"
        pause 0.2
        assert eval get_hp() == 5
        assert eval get_item_quantity("healing_medicine") == 1
        assert eval not can_use_item("healing_medicine")
        keysym "K_ESCAPE"
        pause 0.2
        assert eval renpy.get_screen("inventory_screen") is None
        $ remove_item("healing_medicine")

    testcase all_event_art_exists:
        description "Every monster and random event has its picture."
        assert eval [h for h, d in HAZARD_REGISTRY.items() if d["type"] == "monster" and not renpy.loadable("assets/images/monsters/" + str(get_monster(d["monster_id"]).get("sprite")))] == []
        assert eval [h for h, d in HAZARD_REGISTRY.items() if d["type"] in ("test", "direct") and not renpy.loadable("assets/images/events/" + h + ".png")] == []

    testcase empty_teachers_room:
        description "The teachers' room can be visited and has nothing to do in it."
        $ _test.timeout = 10.0
        $ set_up_event_test("auto_success")
        $ get_opening_temporary_state()["next_hazard_round"] = 9
        click "MAP"
        click "Phòng giáo viên"
        click id "location_intro_window"
        assert eval renpy.get_attributes("bg") == ("teachers_room",)
        assert eval get_location_actions() == []
        click "ACTIONS"
        advance until screen "action_menu"
        $ renpy.hide_screen("action_menu")
        $ renpy.restart_interaction()
        click "MAP"
        click "Phòng học ban đầu"
        click id "location_intro_window"
        assert eval get_remaining_rounds() == 18

    testcase journal_navigation:
        description "The journal opens from the HUD and closes again."
        $ _test.timeout = 10.0
        click "JOURNAL"
        advance until screen "journal_screen"
        click "Close"
        assert eval renpy.get_screen("journal_screen") is None
        assert eval renpy.get_screen("gameplay_hud") is not None

    testcase cards_file:
        description "Cards come from test_cards.json, show their own number, and mistakes in the file are reported."
        assert eval len(TEST_CARD_REGISTRY) == 9
        assert eval INITIAL_TEST_CARD_POOL == {"modifier_0": 2, "modifier_plus_1": 2, "modifier_minus_1": 2, "auto_success": 1, "auto_failure": 1}
        assert eval [get_card_symbol(get_test_card(i)) for i in ("modifier_0", "modifier_plus_1", "curse_3", "auto_success")] == ["0", "+1", "\u22123", ""]
        assert eval [i for i, d in TEST_CARD_REGISTRY.items() if "icon" in d and not renpy.loadable("assets/images/ui/cards/" + d["icon"] + ".svg")] == []
        assert eval [i for i, d in TEST_CARD_REGISTRY.items() if not d.get("icon") and not get_card_symbol(d)] == []
        assert eval "thiếu 'quantity'" in get_cards_error('[{"id": "a"}]')
        assert eval "danh sách" in get_cards_error('{}')
        assert eval "bộ bài trống" in get_cards_error('[{"id": "a", "quantity": 0, "color": "#ffffff", "description": "", "effects": [{"type": "auto_success"}]}]')

    testcase card_draw_through_ui:
        description "The card is turned before HP changes, a click skips the animation, and it also plays to the end alone."
        $ _test.timeout = 10.0
        $ set_up_event_test("auto_failure", "opening_blotted_girl")
        click "ACTIONS"
        click "Kiểm tra bàn học"
        advance until screen "event_window"
        click "Làm bài test"
        pause 0.3
        assert eval renpy.get_screen("card_draw") is not None
        assert eval not renpy.get_screen("card_draw").scope["done"]
        assert eval get_hp() == 5
        pause 1.8
        assert eval renpy.get_screen("card_draw").scope["done"]
        assert eval get_hp() == 5
        click pos (640, 300)
        advance until screen "event_window"
        assert eval get_hp() == 4
        click "Tiếp tục"
        advance until eval active_interaction is None

        $ set_up_event_test("draw_again", "opening_blotted_girl")
        click "ACTIONS"
        click "Kiểm tra bàn học"
        advance until screen "event_window"
        click "Làm bài test"
        pause 0.3
        assert eval len(renpy.get_screen("card_draw").scope["result"]["drawn_cards"]) == 4
        click pos (640, 300)
        pause 0.2
        assert eval renpy.get_screen("card_draw").scope["done"]
        click pos (640, 300)
        advance until screen "event_window"
        click "Tiếp tục"
        advance until eval active_interaction is None

    testcase random_events_through_ui:
        description "A direct event always hurts, and a test event hurts only when the test fails."
        $ _test.timeout = 10.0
        $ set_up_event_test("auto_success")
        click "ACTIONS"
        click "Kiểm tra bàn học"
        advance until screen "event_window"
        click "Tiếp tục"
        advance until eval active_interaction is None
        assert eval get_hp() == 4
        assert eval get_opening_temporary_state()["next_hazard_round"] == 6

        $ set_up_event_test("auto_success", "opening_blotted_girl")
        click "ACTIONS"
        click "Kiểm tra bàn học"
        advance until screen "event_window"
        click "Làm bài test"
        advance until screen "card_draw"
        advance until screen "event_window"
        click "Tiếp tục"
        advance until eval active_interaction is None
        assert eval get_hp() == 5

        $ set_up_event_test("auto_failure", "opening_shifting_shelves")
        click "ACTIONS"
        click "Kiểm tra bàn học"
        advance until screen "event_window"
        click "Làm bài test"
        advance until screen "card_draw"
        advance until screen "event_window"
        click "Tiếp tục"
        advance until eval active_interaction is None
        assert eval get_hp() == 4

    testcase monster_fight_through_ui:
        description "Fights last until the monster dies, is pushed away, or the player dies."
        $ _test.timeout = 10.0
        $ set_up_event_test("auto_success", "opening_shadow_student")
        click "ACTIONS"
        click "Kiểm tra bàn học"
        advance until screen "event_window"
        click "tay không"
        advance until screen "card_draw"
        advance until screen "event_window"
        click "Tiếp tục"
        advance until eval active_interaction is None
        assert eval get_hp() == 5
        assert eval get_remaining_rounds() == 19
        assert eval get_opening_temporary_state()["defeated_hazards"] == ["opening_shadow_student"]
        assert eval get_opening_temporary_state()["next_hazard_round"] == 11

        $ set_up_event_test("auto_success", "opening_locker_crawler", ["guard_club"])
        click "ACTIONS"
        click "Kiểm tra bàn học"
        advance until screen "event_window"
        click "Gậy phòng thân"
        advance until screen "card_draw"
        advance until screen "event_window"
        pause 0.2
        assert eval get_monster_health("opening_locker_crawler") == 1
        assert eval get_hp() == 4
        click "Gậy phòng thân"
        advance until screen "card_draw"
        advance until screen "event_window"
        click "Tiếp tục"
        advance until eval active_interaction is None
        assert eval get_hp() == 4
        assert eval get_monster_health("opening_locker_crawler") == 0

        $ set_up_event_test("auto_success", "opening_locker_crawler")
        click "ACTIONS"
        click "Kiểm tra bàn học"
        advance until screen "event_window"
        click "Đẩy đi chỗ khác"
        advance until screen "card_draw"
        advance until screen "event_window"
        click "Tiếp tục"
        advance until eval active_interaction is None
        assert eval get_hp() == 5
        assert eval get_opening_temporary_state()["moved_hazards"]["opening_locker_crawler"] in get_location_navigation()
        assert eval get_opening_temporary_state()["next_hazard_round"] == 6

        $ set_up_event_test("auto_failure", "opening_locker_crawler", ["guard_club", "crowbar"])
        $ set_hp(2)
        $ previous_deaths = get_death_count()
        click "ACTIONS"
        click "Kiểm tra bàn học"
        advance until screen "event_window"
        click "Xà beng"
        advance until screen "card_draw"
        advance until screen "event_window"
        pause 0.2
        assert eval get_hp() == 1
        click "Đẩy đi chỗ khác"
        advance until screen "card_draw"
        advance until screen "event_window"
        click "Tiếp tục"
        advance until screen "game_over"
        assert eval get_death_reason() == "hp_depleted"
        assert eval get_death_count() == previous_deaths + 1
        click "Respawn"
        advance until screen "location_intro_screen"
        click id "location_intro_window"
        assert eval get_hp() == 5
        assert eval not is_dead()
        assert eval "next_hazard_round" not in get_opening_temporary_state()

    testcase lab_rat_through_ui:
        description "The lab rat attacks on entry, acid always hits, and a cleared lab is safe."
        $ _test.timeout = 10.0
        $ set_up_event_test("auto_failure")
        $ get_opening_temporary_state()["next_hazard_round"] = 9
        click "MAP"
        click "Phòng thí nghiệm hóa"
        advance until screen "event_window"
        assert eval renpy.get_screen("location_intro_screen") is None
        click "Chạy khỏi phòng"
        click "Quay lại"
        assert eval get_hp() == 5
        click "Chạy khỏi phòng"
        click "Phòng y tế"
        click id "location_intro_window"
        assert eval current_location_id == "opening_infirmary"
        assert eval get_hp() == 5
        assert eval get_remaining_rounds() == 18
        assert eval flee_destination is None
        click "MAP"
        click "Phòng thí nghiệm hóa"
        advance until screen "event_window"
        click "tay không"
        advance until screen "card_draw"
        advance until screen "event_window"
        pause 0.2
        assert eval get_hp() == 4
        $ add_item("acid_bottle", 2)
        click "Đẩy đi chỗ khác"
        advance until screen "card_draw"
        advance until screen "event_window"
        pause 0.2
        assert eval get_hp() == 3
        click "Ném Chai axit"
        click "Tiếp tục"
        click id "location_intro_window"
        advance until eval renpy.get_statement_name() == "pause"
        assert eval get_hp() == 3
        assert eval get_item_quantity("acid_bottle") == 1
        assert eval is_hazard_defeated("opening_night_rat")
        assert eval get_opening_temporary_state()["next_hazard_round"] == 13
        click "ACTIONS"
        click "Lấy chai axit"
        advance until eval active_interaction is None
        assert eval get_item_quantity("acid_bottle") == 3
        click "MAP"
        click "Phòng học ban đầu"
        click id "location_intro_window"
        click "MAP"
        click "Phòng thí nghiệm hóa"
        click id "location_intro_window"
        assert eval renpy.get_screen("event_window") is None
        click "MAP"
        click "Phòng học ban đầu"
        click id "location_intro_window"

    testcase running_from_a_random_monster:
        description "A monster met during an action can be escaped, and still blocks the room afterwards."
        $ _test.timeout = 10.0
        $ set_up_event_test("auto_success", "opening_locker_crawler")
        click "ACTIONS"
        click "Kiểm tra bàn học"
        advance until screen "event_window"
        click "Chạy khỏi phòng"
        click "Thư viện"
        click id "location_intro_window"
        assert eval current_location_id == "opening_library"
        assert eval active_interaction is None
        assert eval get_remaining_rounds() == 18
        click "MAP"
        click "Phòng học ban đầu"
        advance until screen "event_window"
        click "Đẩy đi chỗ khác"
        advance until screen "card_draw"
        advance until screen "event_window"
        click "Tiếp tục"
        click id "location_intro_window"
        assert eval current_location_id == "opening_location"
        assert eval get_hp() == 5
        assert eval get_waiting_monster() is None

    testcase travel_costs_a_round:
        description "Moving costs one round, can meet an event on arrival, and can use up the last round."
        $ _test.timeout = 10.0
        $ set_up_event_test("auto_success")
        click "MAP"
        click "Thư viện"
        click id "location_intro_window"
        advance until screen "event_window"
        assert eval get_remaining_rounds() == 19
        click "Làm bài test"
        advance until screen "card_draw"
        advance until screen "event_window"
        click "Tiếp tục"
        advance until eval renpy.get_statement_name() == "pause"
        assert eval current_location_id == "opening_library"
        assert eval get_opening_temporary_state()["used_hazards"] == ["opening_shifting_shelves"]
        assert eval get_hp() == 5

        $ time_state["remaining_rounds"] = 1
        click "MAP"
        click "Phòng học ban đầu"
        advance until screen "game_over"
        assert eval get_death_reason() == "time_expired"
        click "Respawn"
        advance until screen "location_intro_screen"
        assert eval get_remaining_rounds() == 20
        click id "location_intro_window"

    testcase opening_barrier_to_ending:
        description "Plays the barrier, a wrong and a right coin choice, the ending, and a replay through the UI."
        $ _test.timeout = 10.0
        $ [add_item(item_id) for item_id in OPENING_RITUAL_FRAGMENT_IDS]
        click "MAP"
        click "Cổng trường"
        click id "location_intro_window"
        advance until eval renpy.get_statement_name() == "pause"
        assert eval not is_dead()
        assert eval current_location_id == "opening_gate"
        assert eval get_opening_temporary_state()["barrier_seen"]
        assert eval not get_location_actions()
        assert eval get_remaining_rounds() == 19
        click "MAP"
        click "Phòng học ban đầu"
        click id "location_intro_window"
        click "ACTIONS"
        click "Ghép và hoàn thành nghi thức"
        advance until screen "choice"
        click "Giữa tờ giấy"
        advance until eval active_interaction is None
        assert eval not is_opening_ritual_completed()
        assert eval get_remaining_rounds() == 16
        click "ACTIONS"
        click "Ghép và hoàn thành nghi thức"
        advance until screen "choice"
        click "Điểm kết thúc của nét mực"
        advance until eval active_interaction is None
        assert eval is_opening_ritual_completed()
        assert eval get_remaining_rounds() == 15
        click "MAP"
        click "Cổng trường"
        click id "location_intro_window"
        click "ACTIONS"
        click "Chạy ra khỏi trường"
        advance until eval renpy.showing("woman")
        advance until screen "scenario_ending"
        click "Về chọn kịch bản"
        advance until screen "scenario_selection"
        click "Start"
        advance until screen "choice"
        click "Bỏ qua"
        advance until screen "location_intro_screen"
        assert eval get_remaining_rounds() == 20
        assert eval get_opening_ritual_fragment_count() == 0
