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
        item.setdefault("stackable", True)
        item.setdefault("enabled", True)
        ITEM_REGISTRY[item_id] = item
        return True

    def get_item(item_id):
        return ITEM_REGISTRY.get(item_id)
