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
