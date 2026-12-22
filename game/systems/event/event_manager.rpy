init -10 python:
    EVENT_REGISTRY = {}

init -10 python:
    def register_event(event_id, data):
        if event_id in EVENT_REGISTRY:
            return False
        event = dict(data)
        event["id"] = event_id
        event.setdefault("name", event_id)
        event.setdefault("conditions", {})
        event.setdefault("repeatable", False)
        event.setdefault("result", None)
        event.setdefault("handler_label", None)
        event.setdefault("enabled", True)
        EVENT_REGISTRY[event_id] = event
        return True

    def get_event(event_id):
        return EVENT_REGISTRY.get(event_id)

    def is_event_completed(event_id):
        if current_scenario_id is None:
            return False
        state = ensure_scenario_state(current_scenario_id)
        return event_id in state["completed_events"]

    def is_event_available(event_id):
        event = get_event(event_id)
        if event is None or not event["enabled"]:
            return None
        if is_event_completed(event_id) and not event["repeatable"]:
            return None
        if not event_conditions_met(event["conditions"]):
            return None
        return event

    def begin_event(event_id):
        event = is_event_available(event_id)
        if event is None:
            return None, False

        owns_interaction = begin_interaction("event:" + event_id)
        set_interaction_step("event:" + event_id)
        return event, owns_interaction

    def complete_event(event_id):
        event = get_event(event_id)
        if event is None:
            return False
        if current_scenario_id is not None:
            state = ensure_scenario_state(current_scenario_id)
            if event_id not in state["completed_events"]:
                state["completed_events"].append(event_id)
        return True

label run_event(event_id):
    $ event_data, event_owns_interaction = begin_event(event_id)
    if event_data is None:
        "This event is not available."
        return

    if event_data.get("handler_label") and renpy.has_label(event_data["handler_label"]):
        call expression event_data["handler_label"] from _call_expression
    elif event_data.get("result"):
        $ event_result_text = event_data["result"]
        "[event_result_text]"
    else:
        "Event completed."

    $ complete_event(event_id)
    if event_owns_interaction:
        $ complete_active_interaction()
    return
