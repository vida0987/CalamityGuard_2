init -10 python:
    def register_monster(monster_id, data):
        monster_data = dict(data)
        monster_data["type"] = "monster"
        return register_character(monster_id, monster_data)

    def get_monster(monster_id):
        monster = get_character(monster_id)
        if monster is not None and monster["type"] == "monster":
            return monster
        return None
