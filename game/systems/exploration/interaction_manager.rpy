init -10 python:
    INTERACTION_REGISTRY = {}

init -10 python:
    def register_interaction(interaction_id, data):
        if interaction_id in INTERACTION_REGISTRY:
            return False
        interaction = dict(data)
        interaction["id"] = interaction_id
        interaction.setdefault("name", interaction_id)
        interaction.setdefault("description", "")
        interaction.setdefault("type", "custom")
        interaction.setdefault("visible", True)
        interaction.setdefault("available", True)
        interaction.setdefault("repeatable", False)
        interaction.setdefault("result", None)
        INTERACTION_REGISTRY[interaction_id] = interaction
        return True

    def get_interaction(interaction_id):
        return INTERACTION_REGISTRY.get(interaction_id)

    def is_interaction_completed(interaction_id):
        if current_scenario_id is None:
            return False
        state = ensure_scenario_state(current_scenario_id)
        return interaction_id in state["completed_interactions"]

    def can_use_interaction(interaction_id):
        interaction = get_interaction(interaction_id)
        if interaction is None:
            return False
        if not interaction["visible"] or not interaction["available"]:
            return False
        if is_interaction_completed(interaction_id) and not interaction["repeatable"]:
            return False
        return True

    def complete_interaction(interaction_id):
        if not can_use_interaction(interaction_id):
            return False
        if current_scenario_id is None:
            return True

        state = ensure_scenario_state(current_scenario_id)
        if interaction_id not in state["completed_interactions"]:
            state["completed_interactions"].append(interaction_id)
        return True
