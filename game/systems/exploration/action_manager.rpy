init -10 python:
    ACTION_REGISTRY = {}
    SUPPORTED_ACTION_TYPES = ("examine", "npc", "item", "pickup", "event", "custom")

init -10 python:
    def register_action(action_id, data):
        if action_id in ACTION_REGISTRY:
            return False

        action = dict(data)
        action["id"] = action_id
        action.setdefault("name", action_id)
        action.setdefault("type", "custom")
        action.setdefault("description", "")
        action.setdefault("visible", True)
        action.setdefault("available", True)
        action.setdefault("conditions", {})
        action.setdefault("repeatable", False)
        action.setdefault("re_enableable", False)
        action.setdefault("consumes_round", True)
        ACTION_REGISTRY[action_id] = action
        return True

    def get_action(action_id):
        return ACTION_REGISTRY.get(action_id)

    def is_action_completed(action_id):
        if current_scenario_id is None:
            return False
        state = ensure_scenario_state(current_scenario_id)
        return action_id in state["completed_actions"]

    def is_action_available(action):
        if is_dead():
            return False
        if action.get("type") not in SUPPORTED_ACTION_TYPES:
            return False
        if not action.get("visible", True) or not action.get("available", True):
            return False
        if action["type"] == "npc" and get_npc(action.get("target_id")) is None:
            return False
        if action["type"] == "item" and get_item(action.get("target_id")) is None:
            return False
        if action["type"] == "pickup":
            target_item_id = action.get("target_id")
            if get_item(target_item_id) is None:
                return False
            if not get_item(target_item_id)["stackable"] and has_item(target_item_id):
                return False
        if action["type"] == "event" and get_event(action.get("target_id")) is None:
            return False
        if action["type"] == "custom":
            handler_label = action.get("handler_label")
            if not handler_label or not renpy.has_label(handler_label):
                return False
        if not event_conditions_met(action.get("conditions", {})):
            return False
        if not action.get("repeatable", False) and is_action_completed(action["id"]):
            return False
        return True

    def enable_action(action_id):
        action = get_action(action_id)
        if action is None or not action.get("re_enableable", False):
            return False
        if current_scenario_id is None:
            return False

        state = ensure_scenario_state(current_scenario_id)
        if action_id in state["completed_actions"]:
            state["completed_actions"].remove(action_id)
        return True

    def complete_location_action(action_id):
        action = get_action(action_id)
        if action is None:
            return False
        if action.get("repeatable", False) or current_scenario_id is None:
            return True

        state = ensure_scenario_state(current_scenario_id)
        if action_id not in state["completed_actions"]:
            state["completed_actions"].append(action_id)
        return True

    def get_location_actions(location_id=None):
        target_location_id = location_id or current_location_id
        location = get_location(target_location_id)
        if location is None or not location.get("enabled", True):
            return []

        actions = []
        for action_id in location.get("actions", []):
            action = get_action(action_id)
            if action is None or not is_action_available(action):
                continue
            actions.append(action)
        return actions

    def execute_location_action(action_id):
        if is_dead():
            return None
        location = get_location(current_location_id)
        if location is None or action_id not in location.get("actions", []):
            return None

        action = get_action(action_id)
        if action is None or not is_action_available(action):
            return None

        return action

    def get_action_result_text(action):
        return action.get("result_text") or action.get("description") or action["name"]

    def get_action_test_requirement(action):
        test_id = action.get("test_id")
        if not test_id:
            return None
        test = get_stat_test(test_id)
        if test is None:
            return None

        stat_names = {
            "knowledge": "Knowledge",
            "strength": "Strength",
            "willpower": "Willpower",
        }
        stat_type = test["type"]
        player_effective_stats = get_effective_character_stats("player")
        stat_value = player_effective_stats.get(stat_type) if player_effective_stats else None
        active_bonuses = get_active_test_bonuses(test)
        has_missing_bonus = len(active_bonuses) < len(test.get("bonuses", []))
        return {
            "stat_name": stat_names.get(stat_type, stat_type),
            "stat_value": stat_value,
            "bonus_text": "".join(
                " %+d (%s)" % (bonus["value"], bonus["label"])
                for bonus in active_bonuses
            ),
            "hint": test.get("hint", "") if has_missing_bonus else "",
            "difficulty": test["difficulty"],
        }

label run_location_action(action_id):
    $ action = execute_location_action(action_id)
    if action is None:
        return

    $ interaction_owner = begin_interaction("action:" + action_id)
    $ set_interaction_step(action_id)
    $ begin_hazard_timer()
    $ action_succeeded = True
    $ action_cancelled = False

    if action["type"] == "examine":
        $ action_message = get_action_result_text(action)
        "[action_message]"

    elif action["type"] == "npc":
        call screen npc_interaction_screen(action["target_id"])
        if _return == "close":
            $ cancel_active_interaction()
            $ action_cancelled = True
            $ action_succeeded = False

    elif action["type"] == "item":
        $ action_succeeded = add_item(action["target_id"], action.get("quantity", 1))
        if action_succeeded:
            $ action_message = action.get("result_text", "Item added to inventory.")
            "[action_message]"
        else:
            "The item could not be collected."

    elif action["type"] == "pickup":
        $ pickup_item = get_item(action["target_id"])
        $ action_before_text = action.get("before_text")
        if action_before_text:
            "[action_before_text]"
        $ action_succeeded = False
        if pickup_item is not None:
            $ action_succeeded = add_item(action["target_id"], action.get("quantity", 1))
            if action_succeeded:
                $ action_succeeded = has_item(action["target_id"])
        if action_succeeded:
            $ action_message = action.get("result_text", "You picked up " + pickup_item["name"] + ".")
            "[action_message]"
        else:
            "The item could not be collected."

    elif action["type"] == "event":
        call run_event(action["target_id"]) from _call_run_event

    elif action["type"] == "custom":
        call expression action["handler_label"] from _call_expression_1
        if _return is not None:
            $ action_succeeded = bool(_return)

    if not action_cancelled and not check_death_conditions():
        if action.get("consumes_round", True):
            $ round_token = "%s:%s:%s" % (current_scenario_id, action_id, time_state.get("round_index", 0))
            $ advance_round(round_token)

    if action_succeeded and not is_dead():
        $ complete_location_action(action_id)

    if interaction_owner and not action_cancelled and is_hazard_due():
        call run_random_hazard from _call_run_random_hazard_1

    if interaction_owner and flee_destination is not None:
        # Running away leaves the room instead of returning to its description.
        $ active_interaction = None
        call finish_fleeing from _call_action_finish_fleeing
    elif interaction_owner and not is_dead():
        $ complete_active_interaction()

    return
