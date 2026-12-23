init -10 python:
    CHARACTER_REGISTRY = {}

init -10 python:
    def register_character(character_id, data):
        if character_id in CHARACTER_REGISTRY:
            return False
        character = dict(data)
        character["id"] = character_id
        character.setdefault("name", character_id)
        character.setdefault("description", "")
        character.setdefault("type", "npc")
        character.setdefault("image", None)
        character.setdefault("dialogue", None)
        character.setdefault("enabled", True)
        character.setdefault("state", {})
        character.setdefault("interactions", [])
        character.setdefault("profile", {})
        character["profile"].setdefault("stats", {})
        character["profile"]["stats"].setdefault("strength", 0)
        character["profile"]["stats"].setdefault("knowledge", 0)
        character["profile"]["stats"].setdefault("willpower", 0)
        character["profile"].setdefault("vitals", {})
        character["profile"]["vitals"].setdefault("hp", 10)
        character["profile"]["vitals"].setdefault("max_hp", 10)
        character["profile"].setdefault("buffs", [])
        character["profile"].setdefault("debuffs", [])
        character["profile"].setdefault("items", [])
        CHARACTER_REGISTRY[character_id] = character
        return True

    def get_character(character_id):
        return CHARACTER_REGISTRY.get(character_id)

    def character_enabled(character_id):
        character = get_character(character_id)
        return bool(character and character["enabled"])

    def get_character_state(character_id):
        character = get_character(character_id)
        if character is None:
            return None
        if current_scenario_id is None:
            return character["state"]

        state = ensure_scenario_state(current_scenario_id)
        temporary = state["temporary"]
        return temporary.setdefault("characters", {}).setdefault(character_id, dict(character["state"]))

    def set_character_state(character_id, key, value):
        character_state = get_character_state(character_id)
        if character_state is None:
            return False
        character_state[key] = value
        return True

    def clone_character_profile(profile):
        return {
            "stats": dict(profile.get("stats", {})),
            "vitals": dict(profile.get("vitals", {})),
            "buffs": [
                dict(effect, stat_modifiers=dict(effect.get("stat_modifiers", {})))
                for effect in profile.get("buffs", [])
            ],
            "debuffs": [
                dict(effect, stat_modifiers=dict(effect.get("stat_modifiers", {})))
                for effect in profile.get("debuffs", [])
            ],
            "items": [dict(item) for item in profile.get("items", [])],
        }

    def initialize_scenario_profiles(scenario_id):
        state = ensure_scenario_state(scenario_id)
        if state is None:
            return False

        profiles = state["temporary"].setdefault("character_profiles", {})
        for character_id, character in CHARACTER_REGISTRY.items():
            profiles.setdefault(character_id, clone_character_profile(character["profile"]))
        state["temporary"].setdefault("round_number", 1)
        return True

    def get_character_profile(character_id):
        character = get_character(character_id)
        if character is None:
            return None

        if current_scenario_id is None:
            return character["profile"]

        state = scenario_states.get(current_scenario_id)
        if state is None:
            return character["profile"]
        profiles = state.get("temporary", {}).get("character_profiles", {})
        return profiles.get(character_id, character["profile"])

    def get_effective_character_stats(character_id, include_items=True):
        profile = get_character_profile(character_id)
        if profile is None:
            return None

        if character_id == "player":
            stats = get_all_stats()
        else:
            stats = dict(profile["stats"])
        for effect in profile["buffs"] + profile["debuffs"]:
            for stat_id, modifier in effect.get("stat_modifiers", {}).items():
                stats[stat_id] = stats.get(stat_id, 0) + modifier
        if character_id == "player" and include_items:
            for entry in profile["items"]:
                item = get_item(entry.get("id"))
                if item is None:
                    continue
                quantity = entry.get("quantity", 0)
                if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 1:
                    continue
                for item_effect in item["effects"]:
                    if not isinstance(item_effect, dict):
                        continue
                    if item_effect.get("type") != "stat_bonus":
                        continue
                    stat_id = item_effect.get("stat")
                    value = item_effect.get("value", 0)
                    if stat_id not in PRIMARY_STAT_IDS:
                        continue
                    if not isinstance(value, int) or isinstance(value, bool):
                        continue
                    stats[stat_id] = stats.get(stat_id, 0) + (value * quantity)
        return stats

    def get_character_round_data(character_id):
        profile = get_character_profile(character_id)
        character = get_character(character_id)
        if profile is None or character is None:
            return None

        state = scenario_states.get(current_scenario_id) if current_scenario_id else None
        round_number = state.get("temporary", {}).get("round_number", 1) if state else 1
        return {
            "id": character_id,
            "name": character["name"],
            "round": round_number,
            "stats": get_effective_character_stats(character_id),
            "buffs": profile["buffs"],
            "debuffs": profile["debuffs"],
            "items": profile["items"],
        }
