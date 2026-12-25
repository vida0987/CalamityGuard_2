init -10 python:
    ITEM_REGISTRY = {}

init -10 python:
    def register_item(item_id, data):
        if item_id in ITEM_REGISTRY:
            return False
        item = dict(data)
        item["id"] = item_id
        item.setdefault("name", item_id)
        item.setdefault("description", "")
        item.setdefault("icon", None)
        item.setdefault("image", None)
        item.setdefault("item_type", "passive")
        item.setdefault("effects", [])
        item.setdefault("max_stack", 1)
        item.setdefault("stackable", True)
        item.setdefault("enabled", True)
        if not isinstance(item["effects"], list):
            item["effects"] = []
        if not isinstance(item["max_stack"], int) or isinstance(item["max_stack"], bool) or item["max_stack"] < 1:
            item["max_stack"] = 1
        if not item["stackable"]:
            item["max_stack"] = 1
        ITEM_REGISTRY[item_id] = item
        return True

    def get_item(item_id):
        return ITEM_REGISTRY.get(item_id)

    ITEM_IMAGE_FOLDER = "assets/images/items/"
    ITEM_TYPE_NAMES = {
        "key_item": "Vật phẩm quan trọng",
        "consumable": "Đồ dùng một lần",
        "equipment": "Vũ khí",
        "passive": "Vật phẩm",
    }
    ITEM_FIELDS = {
        "name": str,
        "description": str,
        "image": str,
        "item_type": str,
        "stackable": bool,
        "max_stack": int,
        "effects": list,
        "weapon": dict,
        "throwable": dict,
        "enabled": bool,
    }

    def check_item_data(item_id, data):
        # Returns the first mistake found in one item of the file, or None.
        def is_number(value):
            return isinstance(value, int) and not isinstance(value, bool)

        if not isinstance(data, dict):
            return "phải là một khối { }"
        for field in ("name", "description", "image", "item_type"):
            if not data.get(field):
                return "thiếu '%s'" % field
        for field, value in data.items():
            if field not in ITEM_FIELDS:
                return "có mục lạ '%s'" % field
            if not isinstance(value, ITEM_FIELDS[field]) or (ITEM_FIELDS[field] is int and not is_number(value)):
                return "'%s' sai kiểu dữ liệu" % field
        if data["item_type"] not in ITEM_TYPE_NAMES:
            return "'item_type' phải là một trong: " + ", ".join(ITEM_TYPE_NAMES)
        if data.get("max_stack", 1) < 1:
            return "'max_stack' phải từ 1 trở lên"
        for effect in data.get("effects", []):
            if not isinstance(effect, dict) or effect.get("type") not in ("heal", "stat_bonus") or not is_number(effect.get("value")):
                return "'effects' cần 'type' là heal hoặc stat_bonus, và 'value' là số nguyên"
            if effect["type"] == "stat_bonus" and effect.get("stat") not in PRIMARY_STAT_IDS:
                return "'stat' phải là một trong: " + ", ".join(PRIMARY_STAT_IDS)
        if "weapon" in data and not (is_number(data["weapon"].get("damage")) and is_number(data["weapon"].get("hit_bonus"))):
            return "'weapon' cần 'damage' và 'hit_bonus' là số nguyên"
        if "throwable" in data and not (is_number(data["throwable"].get("damage")) and isinstance(data["throwable"].get("text"), str)):
            return "'throwable' cần 'damage' là số nguyên và 'text' là lời kể"
        return None

    def parse_items(source, filename):
        items = parse_json(source, filename)
        if not isinstance(items, dict):
            raise Exception("%s: phải là một khối { } chứa các vật phẩm." % filename)
        for item_id, data in items.items():
            mistake = check_item_data(item_id, data)
            if mistake:
                raise Exception("%s: vật phẩm '%s' %s." % (filename, item_id, mistake))
        return items

    def load_items(filename):
        # Stops the game at startup with a readable message when the file has a mistake.
        items = parse_items(read_data_file(filename), filename)
        for item_id, data in items.items():
            if not register_item(item_id, dict(data, image=ITEM_IMAGE_FOLDER + data["image"])):
                raise Exception("%s: vật phẩm '%s' đã có ở file khác." % (filename, item_id))

    def get_item_effect_lines(item):
        lines = []
        for effect in item["effects"]:
            if effect["type"] == "heal":
                lines.append("Hồi %d HP" % effect["value"])
            elif effect["type"] == "stat_bonus":
                lines.append("+%d %s khi làm bài test" % (effect["value"], effect["stat"].title()))
        if item.get("weapon"):
            line = "Đánh quái: %d sát thương" % item["weapon"]["damage"]
            if item["weapon"]["hit_bonus"]:
                line += ", +%d Strength khi đánh" % item["weapon"]["hit_bonus"]
            lines.append(line)
        if item.get("throwable"):
            lines.append("Ném vào quái: %d sát thương, luôn trúng" % item["throwable"]["damage"])
        return lines
