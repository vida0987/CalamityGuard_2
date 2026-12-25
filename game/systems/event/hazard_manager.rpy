# Where the player runs to; the label that started the encounter does the actual move.
default flee_destination = None

init -10 python:
    HAZARD_REGISTRY = {}
    UNARMED = {"name": "tay không", "damage": 1, "hit_bonus": 0}

init -10 python:
    # Random events, shown in event_window ("title", optional "image" file in assets/images/events/):
    #   {"type": "monster", "title", "monster_id"}
    #   {"type": "test", "title", "text", "test_id", "damage", "resist_text", "fail_text"}
    #   {"type": "direct", "title", "text", "damage"}
    # Harmful books, shown as normal dialogue:
    #   {"type": "mental", "text", "test_id", "damage", "resist_text", "fail_text"}
    def register_hazard(hazard_id, data):
        if hazard_id in HAZARD_REGISTRY or data.get("type") not in ("monster", "test", "direct", "mental"):
            return False
        HAZARD_REGISTRY[hazard_id] = dict(data, id=hazard_id)
        return True

    def get_hazard(hazard_id):
        return HAZARD_REGISTRY.get(hazard_id)

    def get_hazard_config():
        return get_scenario_gameplay_config().get("random_hazards")

    def schedule_next_hazard(intervals=1):
        config_data = get_hazard_config()
        state = ensure_scenario_state(current_scenario_id)["temporary"]
        state["next_hazard_round"] = time_state["round_index"] + config_data["interval"] * intervals

    def begin_hazard_timer():
        # Called before the first action of a run, so the countdown starts at round 0.
        if current_scenario_id is None or not get_hazard_config():
            return
        if "next_hazard_round" not in ensure_scenario_state(current_scenario_id)["temporary"]:
            schedule_next_hazard()

    def hazards_active():
        config_data = get_hazard_config() if current_scenario_id else None
        if not config_data or is_dead():
            return False
        disabled_when = config_data.get("disabled_when")
        return not (disabled_when and event_conditions_met(disabled_when))

    def get_waiting_monster():
        # The living monster in this location, if any: one that lives here, was pushed here,
        # or was left here when the player ran. It blocks the location until dealt with.
        if not hazards_active():
            return None
        moved = ensure_scenario_state(current_scenario_id)["temporary"].get("moved_hazards", {})
        entry_hazard = get_location(current_location_id).get("entry_hazard")
        if entry_hazard and entry_hazard not in moved and not is_hazard_defeated(entry_hazard):
            return entry_hazard
        for hazard_id, location_id in moved.items():
            if location_id == current_location_id and not is_hazard_defeated(hazard_id):
                return hazard_id
        return None

    def is_hazard_defeated(hazard_id):
        return hazard_id in ensure_scenario_state(current_scenario_id)["temporary"].get("defeated_hazards", [])

    def is_hazard_due():
        if not hazards_active():
            return False
        state = ensure_scenario_state(current_scenario_id)["temporary"]
        return time_state["round_index"] >= state.get("next_hazard_round", float("inf"))

    def get_hazard_pool(location_id):
        # A location without its own list uses the shared default list.
        config_data = get_hazard_config()
        return config_data["pools"].get(location_id, config_data["default_pool"])

    def draw_random_hazard():
        # Returns None when every event of this location has been defeated or pushed away.
        state = ensure_scenario_state(current_scenario_id)["temporary"]
        defeated = state.get("defeated_hazards", [])
        moved = state.get("moved_hazards", {})

        # A monster pushed into this location is always met first.
        for hazard_id, location_id in moved.items():
            if location_id == current_location_id and hazard_id not in defeated:
                return hazard_id

        pool = [
            hazard_id for hazard_id in get_hazard_pool(current_location_id)
            if hazard_id not in defeated and hazard_id not in moved
        ]
        if not pool:
            return None
        # Events do not repeat until the whole list has been used.
        used = state.get("used_hazards", [])
        remaining = [hazard_id for hazard_id in pool if hazard_id not in used]
        if not remaining:
            used = [hazard_id for hazard_id in used if hazard_id not in pool]
            remaining = pool
        hazard_id = renpy.random.choice(remaining)
        state["used_hazards"] = used + [hazard_id]
        return hazard_id

    def take_damage(amount):
        return -change_hp(-amount)

    def get_fight_strength():
        # Weapons bring their own hit bonus, so item bonuses are left out here.
        return get_effective_character_stats("player", include_items=False)["strength"]

    def get_weapons():
        # Bare hands are only offered when there is no weapon.
        weapons = [
            dict(get_item(entry["id"])["weapon"], name=get_item(entry["id"])["name"])
            for entry in get_inventory()
            if get_item(entry["id"]) and get_item(entry["id"]).get("weapon")
        ]
        return weapons or [dict(UNARMED)]

    def get_throwables():
        return [
            dict(get_item(entry["id"])["throwable"], item_id=entry["id"], name=get_item(entry["id"])["name"], quantity=entry["quantity"])
            for entry in get_inventory()
            if get_item(entry["id"]) and get_item(entry["id"]).get("throwable")
        ]

    def get_monster_health(monster_id):
        state = ensure_scenario_state(current_scenario_id)["temporary"]
        return state.get("monster_health", {}).get(monster_id, get_monster(monster_id)["health"])

    def get_monster_options(monster):
        difficulty = get_stat_test(monster["test_id"])["difficulty"]
        strength = get_fight_strength()
        options = [
            (
                "Đánh bằng %s: %d sát thương (Strength %d / độ khó %d)" % (
                    weapon["name"], weapon["damage"], strength + weapon["hit_bonus"], difficulty,
                ),
                weapon,
            )
            for weapon in get_weapons()
        ]
        for throwable in get_throwables():
            options.append((
                "Ném %s: %d sát thương, luôn trúng (còn %d)" % (
                    throwable["name"], throwable["damage"], throwable["quantity"],
                ),
                throwable,
            ))
        options.append((
            "Đẩy đi chỗ khác (Strength %d / độ khó %d)" % (
                strength, get_stat_test(monster["push_test_id"])["difficulty"],
            ),
            "push",
        ))
        options.append(("Chạy khỏi phòng (tốn 1 lượt)", "flee"))
        return options

    def flee_from_monster(hazard, destination):
        # The monster stays behind, wounds included.
        global flee_destination
        state = ensure_scenario_state(current_scenario_id)["temporary"]
        state["moved_hazards"] = dict(state.get("moved_hazards", {}), **{hazard["id"]: current_location_id})
        flee_destination = destination

    def draw_monster_turn(hazard, choice):
        # The test behind the player's move, or None for a throw, which always hits.
        monster = get_monster(hazard["monster_id"])
        if choice == "push":
            return run_stat_test(monster["push_test_id"], stat_value=get_fight_strength())
        if "item_id" in choice:
            return None
        bonuses = []
        if choice["hit_bonus"]:
            bonuses = [{"value": choice["hit_bonus"], "label": choice["name"]}]
        return run_stat_test(monster["test_id"], stat_value=get_fight_strength(), extra_bonuses=bonuses)

    def resolve_monster_turn(hazard, choice, result):
        # Applies one exchange, given the result of draw_monster_turn. Returns {"text", "ended"};
        # the monster hits back unless it is dead or gone.
        monster = get_monster(hazard["monster_id"])
        state = ensure_scenario_state(current_scenario_id)["temporary"]

        if choice == "push":
            lines = []
            if result["success"]:
                destination = renpy.random.choice(get_location_navigation())
                state["moved_hazards"] = dict(state.get("moved_hazards", {}), **{hazard["id"]: destination})
                lines.append("%s Tiếng động xa dần về phía: %s." % (
                    monster["push_text"], get_location(destination)["name"],
                ))
                return {"text": "\n".join(lines), "ended": True}
            action_text = "Bạn xô nó, nhưng nó không nhúc nhích."
        else:
            if "item_id" in choice:
                hit = remove_item(choice["item_id"], 1)
                lines = [choice["text"]]
            else:
                hit = result["success"]
                lines = []
            action_text = "Bạn đánh trượt."
            if hit:
                health = max(0, get_monster_health(monster["id"]) - choice["damage"])
                state["monster_health"] = dict(state.get("monster_health", {}), **{monster["id"]: health})
                if health == 0:
                    state["defeated_hazards"] = state.get("defeated_hazards", []) + [hazard["id"]]
                    lines.append(monster["defeat_text"])
                    return {"text": "\n".join(lines), "ended": True}
                action_text = "Đòn đánh trúng, nhưng nó vẫn đứng."

        damage_taken = take_damage(monster["damage"])
        lines.append("%s %s Bạn mất %d HP." % (action_text, monster["hit_text"], damage_taken))
        return {"text": "\n".join(lines), "ended": get_hp() <= 0}

label run_random_hazard:
    $ random_hazard_id = draw_random_hazard()
    if random_hazard_id is not None:
        call run_hazard(random_hazard_id) from _call_run_random_hazard
    # Killing a monster also skips the next event.
    $ schedule_next_hazard(2 if is_hazard_defeated(random_hazard_id) else 1)
    return

label run_waiting_monsters:
    # Meets every monster in this location. Ends early when the player dies or runs.
    $ waiting_monster_id = get_waiting_monster()
    while waiting_monster_id is not None and not is_dead() and flee_destination is None:
        call run_hazard(waiting_monster_id) from _call_run_waiting_monster
        if is_hazard_defeated(waiting_monster_id):
            $ schedule_next_hazard(2)
        elif is_hazard_due():
            # The encounter takes the place of a random event due on arrival.
            $ schedule_next_hazard()
        $ waiting_monster_id = get_waiting_monster()
    return

label run_hazard(hazard_id):
    $ hazard = get_hazard(hazard_id)
    if hazard is None:
        return
    if hazard["type"] == "monster":
        call run_monster_encounter(hazard) from _call_run_monster_encounter
    elif hazard["type"] == "test":
        call run_test_event(hazard) from _call_run_test_event
    elif hazard["type"] == "direct":
        $ damage_taken = take_damage(hazard["damage"])
        call screen event_window(hazard, "%s\nBạn mất %d HP." % (hazard["text"], damage_taken), [("Tiếp tục", True)])
    else:
        call run_mental_strain(hazard) from _call_run_mental_strain
    $ check_death_conditions()
    return

label run_test_event(hazard):
    $ event_test = get_stat_test(hazard["test_id"])
    $ event_note = "%s %d  |  Độ khó %d  |  Thất bại: mất %d HP" % (event_test["type"].capitalize(), get_effective_character_stats("player")[event_test["type"]], event_test["difficulty"], hazard["damage"])
    call screen event_window(hazard, hazard["text"], [("Làm bài test", True)], note=event_note)
    $ test_result = run_stat_test(hazard["test_id"])
    call show_card_draw(test_result) from _call_event_show_card_draw
    if test_result["success"]:
        $ event_text = hazard["resist_text"]
    else:
        $ damage_taken = take_damage(hazard["damage"])
        $ event_text = "%s Bạn mất %d HP." % (hazard["fail_text"], damage_taken)
    call screen event_window(hazard, event_text, [("Tiếp tục", True)])
    return

label run_monster_encounter(hazard):
    $ monster = get_monster(hazard["monster_id"])
    $ event_text = monster["appear_text"]
    if get_monster_health(monster["id"]) < monster["health"]:
        $ event_text = "Nó đã tìm thấy bạn. Những vết thương cũ vẫn còn đó.\n" + event_text
    while True:
        call screen event_window(hazard, event_text, get_monster_options(monster), note="Nếu nó còn sống sau lượt của bạn, nó sẽ đánh trả: mất %d HP." % monster["damage"], monster=monster)
        if _return == "flee":
            call screen event_window(hazard, "Chạy đi đâu? Nó sẽ ở lại phòng này, và chờ.", [(get_location(location_id)["name"], location_id) for location_id in get_location_navigation()] + [("Quay lại", False)], monster=monster, columns=2)
            if _return:
                $ flee_from_monster(hazard, _return)
                return
        else:
            $ monster_choice = _return
            $ test_result = draw_monster_turn(hazard, monster_choice)
            if test_result is not None:
                call show_card_draw(test_result) from _call_monster_show_card_draw
            $ monster_turn = resolve_monster_turn(hazard, monster_choice, test_result)
            $ event_text = monster_turn["text"]
            if monster_turn["ended"]:
                call screen event_window(hazard, event_text, [("Tiếp tục", True)], monster=monster)
                return

label run_mental_strain(hazard):
    $ hazard_text = hazard["text"]
    "[hazard_text]"
    $ test_result = run_stat_test(hazard["test_id"])
    call show_card_draw(test_result) from _call_strain_show_card_draw
    if test_result["success"]:
        $ hazard_text = hazard["resist_text"]
        "[hazard_text]"
    else:
        $ hazard_text = hazard["fail_text"]
        $ damage_taken = take_damage(hazard["damage"])
        "[hazard_text] Bạn mất [damage_taken] HP vì sát thương tinh thần."
    return
