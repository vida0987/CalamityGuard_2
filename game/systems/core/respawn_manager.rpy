init -10 python:
    import copy

    def capture_initial_state(scenario_id=None):
        global scenario_initial_states

        target_scenario_id = scenario_id or current_scenario_id
        gameplay = get_scenario_gameplay_config(target_scenario_id)
        if not target_scenario_id or not gameplay:
            return None

        required_values = (
            "max_rounds",
            "initial_location",
            "initial_hp",
            "initial_max_hp",
            "initial_stats",
            "initial_inventory",
        )
        if any(key not in gameplay for key in required_values):
            return None

        snapshot = copy.deepcopy(gameplay)
        scenario_initial_states = dict(scenario_initial_states)
        scenario_initial_states[target_scenario_id] = snapshot
        renpy.store.scenario_initial_states = scenario_initial_states
        return snapshot

    def get_initial_state(scenario_id=None):
        target_scenario_id = scenario_id or current_scenario_id
        return scenario_initial_states.get(target_scenario_id)

    def reset_gameplay_state():
        global active_interaction
        global current_location_id
        global death_state
        global location_intro_page
        global player_stats
        global temporary_state

        scenario_id = current_scenario_id
        initial_state = get_initial_state(scenario_id) or capture_initial_state(scenario_id)
        if initial_state is None:
            return False

        reset_scenario_state(scenario_id)
        if not initialize_scenario_profiles(scenario_id):
            return False

        player_stats = {
            "hp": initial_state["initial_hp"],
            "max_hp": initial_state["initial_max_hp"],
            "knowledge": initial_state["initial_stats"]["knowledge"],
            "strength": initial_state["initial_stats"]["strength"],
            "willpower": initial_state["initial_stats"]["willpower"],
        }
        player_profile = get_character_profile("player")
        if player_profile is None:
            return False
        player_profile["items"] = copy.deepcopy(initial_state["initial_inventory"])

        active_interaction = None
        current_location_id = None
        location_intro_page = 0
        temporary_state = {}
        reset_test_card_pool()
        if not reset_time():
            return False

        for variable_name in initial_state.get("temporary_store_variables", []):
            if variable_name != "death_count":
                setattr(renpy.store, variable_name, None)

        for screen_name in (
            "location_intro_screen",
            "action_menu",
            "location_screen",
            "inventory_screen",
            "item_detail_screen",
            "journal_screen",
            "test_tutorial_screen",
            "npc_interaction_screen",
            "location_interaction_screen",
            "location_detail",
            "monster_base_screen",
            "ui_notification",
            "game_over",
        ):
            renpy.hide_screen(screen_name)

        initial_location = initial_state["initial_location"]
        if not enter_location(initial_location):
            return False
        return True

    def respawn_character():
        global death_state

        if not is_dead() or not reset_gameplay_state():
            return False
        death_state = {
            "dead": False,
            "reason": None,
        }
        return True
