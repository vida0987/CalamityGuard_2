label opening_placeholder:
    $ enter_location("opening_location")

    scene black
    show screen gameplay_hud

    call show_location_intro("opening_location")
    jump opening_idle

label show_location_intro(location_id):
    $ location_data = get_location(location_id)
    if location_data:
        $ location_intro = location_data.get("intro", location_data["description"])
        $ location_intro_pages = paginate_dialogue_text(location_intro)
        $ location_intro_page = 0
        call screen location_intro_screen(location_data["name"], location_intro_pages)
    return

label opening_idle:
    pause
    jump opening_idle

label opening_action_clue_test:
    $ test_result = perform_stat_test("player", "knowledge", 2)
    if test_result["success"]:
        $ clue_found = collect_clue("placeholder_clue")
        if clue_found:
            "The Knowledge test succeeds. You found the placeholder clue."
        else:
            "The Knowledge test succeeds, but this clue was already collected."
    else:
        "The Knowledge test fails. The clue remains undiscovered."
    return

label opening_action_npc:
    call screen npc_dialogue_screen(character_id="opening_npc")
    return

label opening_action_monster:
    call screen monster_base_screen(monster_id="opening_monster")
    if _return == "challenge":
        $ test_result = perform_stat_test("player", "strength", 2)
        if test_result["success"]:
            "The Strength test succeeds. The placeholder monster backs away."
        else:
            "The Strength test fails. The placeholder monster holds its ground."
    return

label opening_action_end:
    jump end_selected_scenario
