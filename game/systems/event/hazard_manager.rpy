init -10 python:
    HAZARD_REGISTRY = {}

init -10 python:
    # A hazard harms the player and always ends in one of two ways:
    #   {"type": "monster", "monster_id": ...}
    #   {"type": "mental", "text", "test_id", "damage", "resist_text", "fail_text"}
    def register_hazard(hazard_id, data):
        if hazard_id in HAZARD_REGISTRY or data.get("type") not in ("monster", "mental"):
            return False
        HAZARD_REGISTRY[hazard_id] = dict(data, id=hazard_id)
        return True

    def get_hazard(hazard_id):
        return HAZARD_REGISTRY.get(hazard_id)

    def get_hazard_config():
        return get_scenario_gameplay_config().get("random_hazards")

    def schedule_next_hazard():
        config_data = get_hazard_config()
        state = ensure_scenario_state(current_scenario_id)["temporary"]
        low, high = config_data["interval"]
        state["next_hazard_round"] = time_state["round_index"] + renpy.random.randint(low, high)

    def begin_hazard_timer():
        # Called before the first action of a run, so the countdown starts at round 0.
        if current_scenario_id is None or not get_hazard_config():
            return
        if "next_hazard_round" not in ensure_scenario_state(current_scenario_id)["temporary"]:
            schedule_next_hazard()

    def is_hazard_due():
        config_data = get_hazard_config() if current_scenario_id else None
        if not config_data or is_dead():
            return False
        disabled_when = config_data.get("disabled_when")
        if disabled_when and event_conditions_met(disabled_when):
            return False
        state = ensure_scenario_state(current_scenario_id)["temporary"]
        return time_state["round_index"] >= state.get("next_hazard_round", float("inf"))

    def draw_random_hazard():
        # Hazards do not repeat until the whole pool has been used.
        state = ensure_scenario_state(current_scenario_id)["temporary"]
        pool = get_hazard_config()["pool"]
        used = state.get("used_hazards", [])
        remaining = [hazard_id for hazard_id in pool if hazard_id not in used]
        if not remaining:
            used = []
            remaining = list(pool)
        hazard_id = renpy.random.choice(remaining)
        state["used_hazards"] = used + [hazard_id]
        return hazard_id

    def has_weapon():
        return any(
            get_item(entry["id"]) and get_item(entry["id"]).get("is_weapon", False)
            for entry in get_inventory()
        )

    def take_damage(amount):
        return -change_hp(-amount)

label run_random_hazard:
    $ random_hazard_id = draw_random_hazard()
    call run_hazard(random_hazard_id) from _call_run_random_hazard
    # Scheduled afterwards so rounds lost while fleeing do not count.
    $ schedule_next_hazard()
    return

label run_hazard(hazard_id):
    $ hazard = get_hazard(hazard_id)
    if hazard is None:
        return
    if hazard["type"] == "monster":
        call run_monster_encounter(hazard["monster_id"]) from _call_run_monster_encounter
        return

    $ hazard_text = hazard["text"]
    "[hazard_text]"
    $ test_result = run_stat_test(hazard["test_id"])
    "[describe_stat_test_result(test_result)]"
    if test_result["success"]:
        $ hazard_text = hazard["resist_text"]
        "[hazard_text]"
    else:
        $ hazard_text = hazard["fail_text"]
        $ damage_taken = take_damage(hazard["damage"])
        "[hazard_text] Bạn mất [damage_taken] HP vì sát thương tinh thần."
    $ check_death_conditions()
    return

label run_monster_encounter(monster_id):
    $ monster = get_monster(monster_id)
    if monster is None:
        return
    $ monster_text = monster["appear_text"]
    "[monster_text]"
    $ monster_test = get_stat_test(monster["test_id"])

    while not is_dead():
        $ monster_armed_text = "Bạn có gậy để đỡ đòn." if has_weapon() else "Bạn không có gậy: đánh trả chắc chắn sẽ trúng đòn."
        menu:
            "[monster['name']] — độ khó [monster_test['difficulty']], sát thương [monster['damage']]. [monster_armed_text]"
            "Đánh trả":
                pass
            "Bỏ chạy (mất 1 lượt)":
                $ monster_text = monster["flee_text"]
                "[monster_text]"
                $ advance_round("flee:%s:%d" % (monster_id, time_state["round_index"]))
                return

        $ test_result = run_stat_test(monster["test_id"])
        "[describe_stat_test_result(test_result)]"
        if not has_weapon() or not test_result["success"]:
            $ monster_text = monster["hit_text"]
            $ damage_taken = take_damage(monster["damage"])
            "[monster_text] Bạn mất [damage_taken] HP vì sát thương vật lý."
            if check_death_conditions():
                return
        if test_result["success"]:
            $ monster_text = monster["defeat_text"]
            "[monster_text]"
            return
    return
