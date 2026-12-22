init -10 python:
    def begin_interaction(interaction_id):
        global active_interaction

        if active_interaction is not None:
            active_interaction = dict(active_interaction, current_step=interaction_id)
            return False

        hide_location_intro_screen()
        active_interaction = {
            "interaction_id": interaction_id,
            "current_step": interaction_id,
            "scenario_id": current_scenario_id,
            "origin_location_id": current_location_id,
            "explicit_transition": False,
            "terminal": False,
            "status": "active",
        }
        return True

    def set_interaction_step(step_id):
        global active_interaction
        if active_interaction is None:
            return False
        active_interaction = dict(active_interaction, current_step=step_id)
        return True

    def mark_interaction_transition():
        global active_interaction
        if active_interaction is None:
            return False
        active_interaction = dict(active_interaction, explicit_transition=True)
        return True

    def mark_interaction_terminal():
        global active_interaction
        if active_interaction is None:
            return False
        active_interaction = dict(active_interaction, terminal=True)
        return True

    def return_to_previous_location():
        global current_location_id

        interaction = active_interaction
        if interaction is None or interaction.get("terminal"):
            return False
        if interaction.get("explicit_transition"):
            return False
        if current_scenario_id != interaction.get("scenario_id"):
            return False

        origin_location_id = interaction.get("origin_location_id")
        if origin_location_id is None or get_location(origin_location_id) is None:
            return False

        current_location_id = origin_location_id
        return True

    def complete_active_interaction():
        global active_interaction

        if active_interaction is None:
            return False

        interaction = active_interaction
        if (
            not interaction.get("terminal")
            and renpy.get_screen("game_over") is None
            and current_scenario_id == interaction.get("scenario_id")
        ):
            restored_origin = return_to_previous_location()
            if current_location_id is not None:
                show_location_intro_screen(
                    current_location_id,
                    reset_page=True,
                )

        active_interaction = None
        return True

    def cancel_active_interaction():
        global active_interaction

        if active_interaction is None:
            return False

        active_interaction = dict(active_interaction, status="cancelled")
        return complete_active_interaction()
