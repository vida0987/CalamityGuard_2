init -10 python:
    PRIMARY_STAT_IDS = ("knowledge", "strength", "willpower")

    def is_valid_stat_id(stat_id):
        return stat_id in PRIMARY_STAT_IDS

    def is_valid_stat_value(value):
        return isinstance(value, int) and not isinstance(value, bool) and value >= 0

    def get_stat(stat_id):
        if not is_valid_stat_id(stat_id):
            return None
        return player_stats[stat_id]

    def set_stat(stat_id, value):
        if not is_valid_stat_id(stat_id) or not is_valid_stat_value(value):
            return False
        player_stats[stat_id] = value
        return True

    def increase_stat(stat_id, amount):
        if not is_valid_stat_id(stat_id) or not is_valid_stat_value(amount):
            return False
        player_stats[stat_id] += amount
        return player_stats[stat_id]

    def decrease_stat(stat_id, amount):
        if not is_valid_stat_id(stat_id) or not is_valid_stat_value(amount):
            return False
        if amount > player_stats[stat_id]:
            return False
        player_stats[stat_id] -= amount
        return player_stats[stat_id]

    def get_all_stats():
        return {
            "knowledge": player_stats["knowledge"],
            "strength": player_stats["strength"],
            "willpower": player_stats["willpower"],
        }

    def get_hp():
        return player_stats["hp"]

    def get_max_hp():
        return player_stats["max_hp"]

    def set_hp(value):
        if not is_valid_stat_value(value) or value > player_stats["max_hp"]:
            return False
        player_stats["hp"] = value
        return True

    def change_hp(amount):
        if not isinstance(amount, int) or isinstance(amount, bool):
            return False
        previous_hp = player_stats["hp"]
        player_stats["hp"] = max(0, min(player_stats["max_hp"], previous_hp + amount))
        return player_stats["hp"] - previous_hp

    def set_max_hp(value):
        if not is_valid_stat_value(value) or value < 1:
            return False
        player_stats["max_hp"] = value
        if player_stats["hp"] > value:
            player_stats["hp"] = value
        return True

