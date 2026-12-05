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

        return True
