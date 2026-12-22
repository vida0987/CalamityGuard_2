init -10 python:
    def event_conditions_met(conditions):
        if not conditions:
            return True

        required_location = conditions.get("location")
        if required_location is not None and current_location_id != required_location:
            return False

        for item_id in conditions.get("items", []):
            if not has_item(item_id):
                return False

        for clue_id in conditions.get("clues", []):
            if not has_clue(clue_id):
                return False

        for event_id in conditions.get("completed_events", []):
            if not is_event_completed(event_id):
                return False

        temporary_requirements = conditions.get("temporary_state", {})
        if temporary_requirements:
            if current_scenario_id is None:
                return False
            state = ensure_scenario_state(current_scenario_id)
            if state is None:
                return False
            for key, expected_value in temporary_requirements.items():
                if state["temporary"].get(key) != expected_value:
                    return False

        permanent_requirement = conditions.get("permanent_progress")
        if permanent_requirement is not None:
            category, entry_id = permanent_requirement
            if not has_permanent_progress(category, entry_id):
                return False

        missing_permanent_requirement = conditions.get("not_permanent_progress")
        if missing_permanent_requirement is not None:
            category, entry_id = missing_permanent_requirement
            if has_permanent_progress(category, entry_id):
                return False

        return True
