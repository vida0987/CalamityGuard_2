init -10 python:
    def ensure_scenario_state(scenario_id):
        if not scenario_exists(scenario_id):
            return None

        if scenario_id not in scenario_states:
            scenario_states[scenario_id] = {
                "completed": False,
                "visited_locations": [],
                "collected_items": [],
                "collected_clues": [],
                "completed_events": [],
                "completed_interactions": [],
                "completed_actions": [],
                "temporary": {},
            }
        else:
            scenario_states[scenario_id].setdefault("completed_interactions", [])
            scenario_states[scenario_id].setdefault("completed_actions", [])
        return scenario_states[scenario_id]

    def reset_scenario_state(scenario_id):
        if not scenario_exists(scenario_id):
            return False

        scenario_states[scenario_id] = {
            "completed": False,
            "visited_locations": [],
            "collected_items": [],
            "collected_clues": [],
            "completed_events": [],
            "completed_interactions": [],
            "completed_actions": [],
            "temporary": {},
        }
        return True

    def mark_permanent_progress(category, entry_id):
        if category not in ("memories", "lore", "documents"):
            return False
        if entry_id not in permanent_progress[category]:
            permanent_progress[category].append(entry_id)
        return True

    def has_permanent_progress(category, entry_id):
        if category not in ("memories", "lore", "documents"):
            return False
        return entry_id in permanent_progress[category]

    def is_scenario_completed(scenario_id):
        state = ensure_scenario_state(scenario_id)
        return bool(state and state["completed"])

    def set_scenario_completed(scenario_id, completed=True):
        state = ensure_scenario_state(scenario_id)
        if state is None:
            return False
        state["completed"] = completed
        return True
