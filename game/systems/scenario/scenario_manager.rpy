init -10 python:
    def start_scenario(scenario_id):
        global current_scenario_id
        global current_location_id

        if not scenario_exists(scenario_id):
            return False
        if not scenario_enabled(scenario_id):
            return False

        ensure_scenario_state(scenario_id)
        current_scenario_id = scenario_id
        current_location_id = None
        initialize_scenario_profiles(scenario_id)
        return True

    def end_scenario(scenario_id):
        global current_scenario_id
        global current_location_id

        if not scenario_exists(scenario_id):
            return False
        set_scenario_completed(scenario_id, True)
        current_location_id = None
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
