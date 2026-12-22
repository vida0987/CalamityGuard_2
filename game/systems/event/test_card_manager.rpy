init -10 python:
    TEST_CARD_REGISTRY = {}
    INITIAL_TEST_CARD_POOL = {
        "modifier_0": 2,
        "modifier_plus_1": 2,
        "modifier_minus_1": 2,
        "auto_success": 1,
        "auto_failure": 1,
    }
    TEST_CARD_MAX_EXTRA_DRAWS = 3

init -10 python:
    def register_test_card(card_id, data):
        if not isinstance(card_id, str) or not card_id or card_id in TEST_CARD_REGISTRY:
            return False
        if not isinstance(data, dict):
            return False

        card = dict(data)
        card["id"] = card_id
        card.setdefault("name", card_id)
        card.setdefault("description", "")
        card.setdefault("effects", [])
        if not isinstance(card["effects"], list):
            card["effects"] = []
        TEST_CARD_REGISTRY[card_id] = card
        return True

    def get_test_card(card_id):
        return TEST_CARD_REGISTRY.get(card_id)

    def initialize_test_card_pool():
        global test_card_pool
        if test_card_pool is None:
            test_card_pool = dict(INITIAL_TEST_CARD_POOL)
        return get_card_pool()

    def reset_test_card_pool():
        global test_card_pool
        test_card_pool = dict(INITIAL_TEST_CARD_POOL)
        return get_card_pool()

    def get_card_pool():
        result = {}
        for card_id, quantity in test_card_pool.items():
            if card_id in TEST_CARD_REGISTRY and isinstance(quantity, int) and not isinstance(quantity, bool) and quantity > 0:
                result[card_id] = quantity
        return result

    def set_card_pool_quantity(card_id, quantity):
        global test_card_pool
        if card_id not in TEST_CARD_REGISTRY:
            return False
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 0:
            return False
        test_card_pool = dict(test_card_pool)
        test_card_pool[card_id] = quantity
        return True

    def add_card_to_pool(card_id, quantity=1):
        if card_id not in TEST_CARD_REGISTRY:
            return False
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 0:
            return False
        current = test_card_pool.get(card_id, 0)
        if not isinstance(current, int) or isinstance(current, bool):
            current = 0
        return set_card_pool_quantity(card_id, current + quantity)

    def remove_card_from_pool(card_id, quantity=1):
        if card_id not in TEST_CARD_REGISTRY:
            return False
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 0:
            return False
        current = test_card_pool.get(card_id, 0)
        if not isinstance(current, int) or isinstance(current, bool):
            current = 0
        return set_card_pool_quantity(card_id, max(0, current - quantity))

    def get_card_probability(card_id):
        pool = get_card_pool()
        total = sum(pool.values())
        if total <= 0 or card_id not in pool:
            return 0.0
        return pool[card_id] / float(total)

    def draw_random_test_card():
        pool = get_card_pool()
        total = sum(pool.values())
        if total <= 0:
            return None

        entries = []
        for card_id, quantity in pool.items():
            entries.extend([card_id] * quantity)
        return renpy.random.choice(entries)

    def describe_test_card(card_id):
        card = get_test_card(card_id)
        if card is None:
            return card_id
        return card["name"]

    def describe_test_effects(applied_effects):
        descriptions = []
        for effect in applied_effects:
            if not effect.get("applied"):
                continue
            effect_type = effect.get("type")
            if effect_type == "test_modifier":
                descriptions.append("Modifier %+d" % effect.get("value", 0))
            elif effect_type == "hp_change":
                descriptions.append("HP %d" % effect.get("value", 0))
            elif effect_type == "auto_success":
                descriptions.append("Automatic Success")
            elif effect_type == "auto_failure":
                descriptions.append("Automatic Failure")
            elif effect_type == "draw_again":
                descriptions.append("Draw Again")
        return "; ".join(descriptions) if descriptions else "No effect"

init 0 python:
    register_test_card("modifier_0", {
        "name": "Trung tính",
        "description": "Không thay đổi điểm bài test.",
        "effects": [{"type": "test_modifier", "value": 0}],
    })
    register_test_card("modifier_plus_1", {
        "name": "Thuận lợi",
        "description": "Tăng điểm bài test thêm 1.",
        "effects": [{"type": "test_modifier", "value": 1}],
    })
    register_test_card("modifier_minus_1", {
        "name": "Bất lợi",
        "description": "Giảm điểm bài test 1.",
        "effects": [{"type": "test_modifier", "value": -1}],
    })
    register_test_card("auto_success", {
        "name": "Thành công tự động",
        "description": "Tự động vượt qua bài test.",
        "effects": [{"type": "auto_success"}],
    })
    register_test_card("auto_failure", {
        "name": "Thất bại tự động",
        "description": "Tự động thất bại bài test.",
        "effects": [{"type": "auto_failure"}],
    })
    register_test_card("curse_2", {
        "name": "Lời nguyền -2",
        "description": "Giảm điểm bài test 2.",
        "effects": [{"type": "test_modifier", "value": -2}],
    })
    register_test_card("curse_3", {
        "name": "Lời nguyền -3",
        "description": "Giảm điểm bài test 3.",
        "effects": [{"type": "test_modifier", "value": -3}],
    })
    register_test_card("blood_price", {
        "name": "Cái giá bằng máu",
        "description": "Giảm điểm bài test 3 và HP 1.",
        "effects": [
            {"type": "test_modifier", "value": -3},
            {"type": "hp_change", "value": -1},
        ],
    })
    register_test_card("draw_again", {
        "name": "Rút thêm",
        "description": "Rút thêm một lá bài.",
        "effects": [{"type": "draw_again", "value": 1}],
    })
