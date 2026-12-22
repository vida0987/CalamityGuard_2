init 0 python:
    register_character("player", {
        "name": "Main",
        "description": "Học sinh mắc kẹt trong vòng lặp.",
        "type": "player",
        "profile": {
            "stats": {"knowledge": 5, "strength": 4, "willpower": 5},
            "vitals": {"hp": 5, "max_hp": 5},
            "buffs": [],
            "debuffs": [],
            "items": [
                {"id": "handkerchief", "quantity": 1},
                {"id": "ritual_coin", "quantity": 1},
            ],
        },
    })
