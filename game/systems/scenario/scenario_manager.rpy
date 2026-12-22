init -10 python:
    def start_scenario(scenario_id):
        global current_scenario_id
        global current_location_id
        global permanent_progress

        if not scenario_exists(scenario_id):
            return False
        if not scenario_enabled(scenario_id):
            return False

        is_new_scenario_state = scenario_id not in scenario_states
        is_replay = is_scenario_completed(scenario_id)
        ensure_scenario_state(scenario_id)
        current_scenario_id = scenario_id
        current_location_id = None
        initialize_scenario_profiles(scenario_id)
        if capture_initial_state(scenario_id) is None:
            return False
        if is_replay:
            # Replaying a finished scenario starts a fresh run; only death_count is kept.
            permanent_progress = {
                "memories": [],
                "lore": [],
                "documents": [],
            }
            if not reset_gameplay_state():
                return False
        elif is_new_scenario_state:
            initial_state = get_initial_state(scenario_id)
            player_stats["hp"] = initial_state["initial_hp"]
            player_stats["max_hp"] = initial_state["initial_max_hp"]
            for stat_id, value in initial_state["initial_stats"].items():
                if is_valid_stat_id(stat_id):
                    player_stats[stat_id] = value
            player_profile = get_character_profile("player")
            player_profile["items"] = [
                dict(item) for item in initial_state["initial_inventory"]
            ]
        if time_state.get("scenario_id") != scenario_id:
            if not reset_time():
                return False
        if scenario_id == "opening" and not migrate_opening_starting_inventory():
            return False
        return True

    def end_scenario(scenario_id):
        global current_scenario_id
        global current_location_id

        if not scenario_exists(scenario_id):
            return False
        set_scenario_completed(scenario_id, True)
        current_location_id = None
        mark_interaction_terminal()
        complete_active_interaction()
        current_scenario_id = None
        return True

    def get_current_scenario():
        if current_scenario_id is None:
            return None
        return get_scenario(current_scenario_id)

    def check_scenario_status(scenario_id):
        if not scenario_exists(scenario_id):
            return "invalid"
        if is_scenario_completed(scenario_id):
            return "completed"
        if scenario_id == current_scenario_id:
            return "in_progress"
        return "available"
