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

    def trigger_event(event_id):
        event = get_event(event_id)
        if event is None or not event["enabled"]:
            return False
        if is_event_completed(event_id) and not event["repeatable"]:
            return False
        if not event_conditions_met(event["conditions"]):
            return False

        if current_scenario_id is not None:
            state = ensure_scenario_state(current_scenario_id)
            if event_id not in state["completed_events"]:
                state["completed_events"].append(event_id)
        return True
