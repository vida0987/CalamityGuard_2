init -10 python:
    def get_scenario_gameplay_config(scenario_id=None):
        target_scenario_id = scenario_id or current_scenario_id
        scenario = get_scenario(target_scenario_id) if target_scenario_id else None
        return scenario.get("gameplay", {}) if scenario else {}

    def get_max_rounds():
        if time_state.get("scenario_id") == current_scenario_id and time_state.get("max_rounds"):
            return time_state["max_rounds"]
        return get_scenario_gameplay_config().get("max_rounds", 0)

    def get_remaining_rounds():
        if time_state.get("scenario_id") != current_scenario_id:
            return get_max_rounds()
        return time_state.get("remaining_rounds", 0)

    def initialize_time():
        global time_state
        gameplay = get_scenario_gameplay_config()
        max_rounds = gameplay.get("max_rounds", 0)
        if not isinstance(max_rounds, int) or isinstance(max_rounds, bool) or max_rounds < 1:
            return False

        time_state = {
            "scenario_id": current_scenario_id,
            "max_rounds": max_rounds,
            "remaining_rounds": max_rounds,
            "round_index": 0,
            "last_round_token": None,
        }
        return True

    def reset_time():
        return initialize_time()

    def is_time_expired():
        return get_remaining_rounds() <= 0

    def advance_round(round_token=None):
        global time_state

        if current_scenario_id is None or is_dead():
            return False
        if time_state.get("scenario_id") != current_scenario_id:
            if not initialize_time():
                return False

        if round_token is not None and time_state.get("last_round_token") == round_token:
            return time_state["remaining_rounds"]

        remaining_rounds = max(0, time_state["remaining_rounds"] - 1)
        time_state = dict(
            time_state,
            remaining_rounds=remaining_rounds,
            round_index=time_state.get("round_index", 0) + 1,
            last_round_token=round_token,
        )
        check_death_conditions()
        return remaining_rounds
