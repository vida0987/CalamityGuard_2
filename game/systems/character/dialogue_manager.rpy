init -10 python:
    DIALOGUE_REGISTRY = {}

init -10 python:
    def register_dialogue(dialogue_id, data):
        if dialogue_id in DIALOGUE_REGISTRY:
            return False
        dialogue = dict(data)
        dialogue["id"] = dialogue_id
        dialogue.setdefault("speaker", None)
        dialogue.setdefault("text", "")
        dialogue.setdefault("lines", [dialogue["text"]] if dialogue["text"] else [])
        dialogue.setdefault("choices", [])
        dialogue.setdefault("conditions", {})
        dialogue.setdefault("result", None)
        DIALOGUE_REGISTRY[dialogue_id] = dialogue
        return True

    def get_dialogue(dialogue_id):
        return DIALOGUE_REGISTRY.get(dialogue_id)

    def get_dialogue_lines(dialogue_id):
        dialogue = get_dialogue(dialogue_id)
        if dialogue is None:
            return ["Dialogue unavailable."]

        lines = dialogue.get("lines") or ([dialogue["text"]] if dialogue.get("text") else [])
        return lines or ["Dialogue unavailable."]

    def get_visible_dialogue_choices(dialogue_id):
        dialogue = get_dialogue(dialogue_id)
        if dialogue is None:
            return []

        visible = []
        for choice in dialogue["choices"]:
            conditions = choice.get("conditions", {})
            if event_conditions_met(conditions):
                visible.append(choice)
        return visible

    def record_dialogue(dialogue_id):
        if current_scenario_id is None:
            return
        state = ensure_scenario_state(current_scenario_id)
        history = state["temporary"].setdefault("dialogue_history", [])
        if dialogue_id not in history:
            history.append(dialogue_id)
