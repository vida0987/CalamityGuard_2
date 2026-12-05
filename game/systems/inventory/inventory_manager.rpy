init -10 python:
    def get_inventory():
        profile = get_character_profile("player")
        return profile["items"] if profile is not None else []

    def add_item(item_id, quantity=1):
        item = get_item(item_id)
        if item is None or not item["enabled"] or quantity < 1:
            return False
        inventory = get_inventory()

        for entry in inventory:
            if entry["id"] == item_id:
                entry["quantity"] += quantity
                return True

        inventory.append({"id": item_id, "quantity": quantity})
        return True

    def remove_item(item_id, quantity=1):
        if quantity < 1:
            return False
        inventory = get_inventory()

        for entry in inventory:
            if entry["id"] == item_id:
                entry["quantity"] -= quantity
                if entry["quantity"] <= 0:
                    inventory.remove(entry)
                return True
        return False

    def has_item(item_id, quantity=1):
        inventory = get_inventory()
        for entry in inventory:
            if entry["id"] == item_id:
                return entry["quantity"] >= quantity
        return False

    def get_inventory_item(item_id):
        inventory = get_inventory()
        for entry in inventory:
            if entry["id"] == item_id:
                return dict(entry)
        return None
