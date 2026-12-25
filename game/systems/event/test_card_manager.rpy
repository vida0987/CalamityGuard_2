init -10 python:
    TEST_CARD_REGISTRY = {}
    INITIAL_TEST_CARD_POOL = {}  # filled from test_cards.json
    TEST_CARD_MAX_EXTRA_DRAWS = 3

init -10 python:
    def register_test_card(card_id, data):
        if not isinstance(card_id, str) or not card_id or card_id in TEST_CARD_REGISTRY:
            return False
        if not isinstance(data, dict):
            return False

        card = dict(data)
        card["id"] = card_id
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

    TEST_CARD_FIELDS = {
        "id": str,
        "quantity": int,
        "color": str,
        "icon": str,
        "description": str,
        "effects": list,
    }
    TEST_CARD_EFFECT_TYPES = ("test_modifier", "hp_change", "auto_success", "auto_failure", "draw_again")

    def check_test_card_data(card):
        # Returns the first mistake found in one card of the file, or None.
        import re

        def is_number(value):
            return isinstance(value, int) and not isinstance(value, bool)

        for field in ("id", "quantity", "color", "description", "effects"):
            if field not in card:
                return "thiếu '%s'" % field
        for field, value in card.items():
            if field not in TEST_CARD_FIELDS:
                return "có mục lạ '%s'" % field
            if not isinstance(value, TEST_CARD_FIELDS[field]) or (TEST_CARD_FIELDS[field] is int and not is_number(value)):
                return "'%s' sai kiểu dữ liệu" % field
        if card["quantity"] < 0:
            return "'quantity' không được âm"
        if not re.match(r"^#[0-9a-fA-F]{6}$", card["color"]):
            return "'color' phải có dạng #rrggbb"
        if not card["effects"]:
            return "'effects' đang trống"
        for effect in card["effects"]:
            if not isinstance(effect, dict) or effect.get("type") not in TEST_CARD_EFFECT_TYPES:
                return "'effects' cần 'type' là một trong: " + ", ".join(TEST_CARD_EFFECT_TYPES)
            if not effect["type"].startswith("auto_") and not is_number(effect.get("value")):
                return "'effects' loại %s cần 'value' là số nguyên" % effect["type"]
        return None

    def parse_test_cards(source, filename):
        cards = parse_json(source, filename)
        if not isinstance(cards, list) or not cards:
            raise Exception("%s: phải là một danh sách [ ] chứa các lá bài." % filename)
        for number, card in enumerate(cards, 1):
            if not isinstance(card, dict):
                raise Exception("%s: lá bài thứ %d phải là một khối { }." % (filename, number))
            mistake = check_test_card_data(card)
            if mistake:
                raise Exception("%s: lá bài '%s' (thứ %d) %s." % (filename, card.get("id", "?"), number, mistake))
        if not any(card["quantity"] for card in cards):
            raise Exception("%s: bộ bài trống, cần ít nhất một lá có 'quantity' từ 1 trở lên." % filename)
        return cards

    def load_test_cards(filename):
        for card in parse_test_cards(read_data_file(filename), filename):
            if not register_test_card(card["id"], card):
                raise Exception("%s: lá bài '%s' bị khai báo hai lần." % (filename, card["id"]))
            if card["quantity"]:
                INITIAL_TEST_CARD_POOL[card["id"]] = card["quantity"]

    def get_card_symbol(card):
        # The number on the card always comes from its effect, so the two cannot disagree.
        modifiers = [effect["value"] for effect in card["effects"] if effect["type"] == "test_modifier"]
        if not modifiers:
            return ""
        value = sum(modifiers)
        return "0" if value == 0 else ("+%d" % value if value > 0 else "\u2212%d" % -value)

init 0 python:
    load_test_cards("systems/event/test_cards.json")
