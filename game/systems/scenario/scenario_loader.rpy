label start_selected_scenario:
    if current_scenario_id is None:
        jump scenario_selection

    $ scenario = get_scenario(current_scenario_id)
    if scenario is None:
        jump scenario_selection

    jump expression scenario["entry_label"]

label end_selected_scenario:
    hide screen gameplay_hud
    $ end_scenario(current_scenario_id)
    jump return_to_selection

label return_to_selection:
    $ temporary_state.clear()
    jump scenario_selection

label restart_selected_scenario:
    $ reset_scenario_state(current_scenario_id)
    $ start_scenario(current_scenario_id)
    jump start_selected_scenario

label respawn_after_death:
    if not respawn_character():
        "Respawn could not be completed."
        return

    $ scenario = get_scenario(current_scenario_id)
    if scenario is None:
        jump scenario_selection
    # Respawning may skip a prologue that only belongs at the start of the scenario.
    jump expression scenario.get("respawn_label", scenario["entry_label"])
