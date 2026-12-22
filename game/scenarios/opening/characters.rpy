init 0 python:
    register_character("player", {
        "name": "Main",
        "description": "Học sinh mắc kẹt trong vòng lặp.",
        "type": "player",
        "profile": {
            "stats": {"knowledge": 12, "strength": 8, "willpower": 10},
            "vitals": {"hp": 100, "max_hp": 100},
            "buffs": [],
            "debuffs": [],
            "items": [
                {"id": "handkerchief", "quantity": 1},
                {"id": "ritual_coin", "quantity": 1},
            ],
        },
    })
