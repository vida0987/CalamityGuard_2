init -10 python:
    CLUE_REGISTRY = {}

init -10 python:
    def register_clue(clue_id, data):
        if clue_id in CLUE_REGISTRY:
            return False
        clue = dict(data)
        clue["id"] = clue_id
        clue.setdefault("name", clue_id)
        clue.setdefault("description", "")
        clue.setdefault("enabled", True)
        CLUE_REGISTRY[clue_id] = clue
        return True

    def get_clue(clue_id):
        return CLUE_REGISTRY.get(clue_id)

    def collect_clue(clue_id):
        clue = get_clue(clue_id)
        if clue is None or not clue["enabled"] or current_scenario_id is None:
            return False

        state = ensure_scenario_state(current_scenario_id)
        if clue_id not in state["collected_clues"]:
            state["collected_clues"].append(clue_id)
            if current_scenario_id == "opening":
                mark_permanent_progress("lore", clue_id)
            return True
        return False

    def has_clue(clue_id):
        if current_scenario_id is None:
            return False
        state = ensure_scenario_state(current_scenario_id)
        return (
            clue_id in state["collected_clues"]
            or (
                current_scenario_id == "opening"
                and has_permanent_progress("lore", clue_id)
            )
        )
