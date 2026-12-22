default current_scenario_id = None
default current_location_id = None
default global_progress = {}
default scenario_states = {}
default temporary_state = {}
default location_intro_page = 0
default active_interaction = None
default death_count = 0
default death_state = {
    "dead": False,
    "reason": None,
}
default time_state = {
    "scenario_id": None,
    "max_rounds": 20,
    "remaining_rounds": 20,
    "round_index": 0,
    "last_round_token": None,
}
default scenario_initial_states = {}
default player_stats = {
    "hp": 5,
    "max_hp": 5,
    "knowledge": 5,
    "strength": 4,
    "willpower": 5,
}
default permanent_progress = {
    "memories": [],
    "lore": [],
    "documents": [],
}
default test_card_pool = {
    "modifier_0": 2,
    "modifier_plus_1": 2,
    "modifier_minus_1": 2,
    "auto_success": 1,
    "auto_failure": 1,
}
