init -10 python:
    def get_inventory():
        profile = get_character_profile("player")
        return profile["items"] if profile is not None else []

    def get_inventory_items():
        return [
            dict(entry)
            for entry in get_inventory()
            if isinstance(entry, dict)
        ]

    def get_item_data(item_id):
        return get_item(item_id)

    def get_item_quantity(item_id):
        if not isinstance(item_id, str):
            return 0
        inventory = get_inventory()
        for entry in inventory:
            if isinstance(entry, dict) and entry.get("id") == item_id:
                quantity = entry.get("quantity", 0)
                return quantity if isinstance(quantity, int) and not isinstance(quantity, bool) else 0
        return 0

    def add_item(item_id, quantity=1):
        item = get_item(item_id)
        if item is None or not item["enabled"]:
            return False
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 1:
            return False
        profile = get_character_profile("player")
        if profile is None:
            return False
        inventory = [dict(entry) for entry in profile.get("items", [])]

        for entry in inventory:
            if entry["id"] == item_id:
                if not item["stackable"]:
                    return False
                current_quantity = entry.get("quantity", 0)
                if not isinstance(current_quantity, int) or isinstance(current_quantity, bool):
                    return False
                new_quantity = current_quantity + quantity
                if new_quantity > item["max_stack"]:
                    new_quantity = item["max_stack"]
                if new_quantity == current_quantity:
                    return False
                entry["quantity"] = new_quantity
                profile["items"] = inventory
                return True

        if not item["stackable"] and quantity > 1:
            quantity = 1
        inventory.append({"id": item_id, "quantity": quantity})
        profile["items"] = inventory
        return True

    def remove_item(item_id, quantity=1):
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 1:
            return False
        profile = get_character_profile("player")
        if profile is None:
            return False
        inventory = [dict(entry) for entry in profile.get("items", [])]

        for index, entry in enumerate(inventory):
            if entry["id"] == item_id:
                current_quantity = entry.get("quantity", 0)
                if not isinstance(current_quantity, int) or isinstance(current_quantity, bool):
                    return False
                if current_quantity <= quantity:
                    del inventory[index]
                else:
                    entry["quantity"] = current_quantity - quantity
                profile["items"] = inventory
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

    def get_item_heal_value(item_id):
        item = get_item(item_id)
        if item is None:
            return 0
        return sum(effect["value"] for effect in item["effects"] if effect.get("type") == "heal")

    def can_use_item(item_id):
        return (
            get_item_heal_value(item_id) > 0
            and has_item(item_id)
            and not is_dead()
            and get_hp() < get_max_hp()
        )

    def use_item(item_id):
        if not can_use_item(item_id) or not remove_item(item_id):
            return False
        change_hp(get_item_heal_value(item_id))
        return True
