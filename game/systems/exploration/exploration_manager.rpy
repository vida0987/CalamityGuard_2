init -10 python:
    def get_available_interactions(location_id=None):
        target_location = location_id or current_location_id
        location = get_location(target_location)
        if location is None:
            return []

        return [
            get_interaction(interaction_id)
            for interaction_id in location["interactions"]
            if can_use_interaction(interaction_id)
        ]

    def get_available_characters(location_id=None):
        target_location = location_id or current_location_id
        location = get_location(target_location)
        if location is None:
            return []

        return [
            get_character(character_id)
            for character_id in location["characters"]
            if character_enabled(character_id)
        ]

    def get_location_navigation(location_id=None):
        target_location = location_id or current_location_id
        location = get_location(target_location)
        if location is None:
            return []
        return [destination for destination in location["navigation"] if location_enabled(destination)]
