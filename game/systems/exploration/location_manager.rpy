init -10 python:
    LOCATION_REGISTRY = {}

init -10 python:
    def register_location(location_id, data):
        if location_id in LOCATION_REGISTRY:
            return False
        location = dict(data)
        location["id"] = location_id
        location.setdefault("name", location_id)
        location.setdefault("description", "")
        location.setdefault("background", None)
        location.setdefault("actions", [])
        location.setdefault("interactions", [])
        location.setdefault("characters", [])
        location.setdefault("events", [])
        location.setdefault("navigation", [])
        location.setdefault("enabled", True)
        LOCATION_REGISTRY[location_id] = location
        return True

    def get_location(location_id):
        return LOCATION_REGISTRY.get(location_id)

    def enter_location(location_id):
        global current_location_id
        location = get_location(location_id)
        if location is None or not location["enabled"]:
            return False

        if current_location_id != location_id:
            mark_interaction_transition()
        current_location_id = location_id
        state = ensure_scenario_state(current_scenario_id) if current_scenario_id else None
        if state is not None and location_id not in state["visited_locations"]:
            state["visited_locations"].append(location_id)
        return True

    def show_location_intro_screen(location_id, reset_page=True):
        global location_intro_page

        location = get_location(location_id)
        if location is None:
            return False
        renpy.hide_screen("location_intro_screen")

        intro = location.get("intro", location["description"])
        pages = paginate_dialogue_text(intro)
        if reset_page:
            location_intro_page = 0
        renpy.show_screen("location_intro_screen", location["name"], pages)
        return True

    def hide_location_intro_screen():
        renpy.hide_screen("location_intro_screen")
        return True

    def leave_location(location_id=None):
        global current_location_id
        if location_id is None or current_location_id == location_id:
            current_location_id = None
            return True
        return False

    def location_enabled(location_id):
        location = get_location(location_id)
        return bool(location and location["enabled"])
