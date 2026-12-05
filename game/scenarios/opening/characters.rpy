init 0 python:
    register_character("player", {
        "name": "Player",
        "description": "Player profile used as the source for round stats and inventory.",
        "type": "player",
        "profile": {
            "stats": {"strength": 2, "knowledge": 3, "willpower": 2},
            "vitals": {"health": 10, "max_health": 10, "willpower": 10, "max_willpower": 10},
            "buffs": [],
            "debuffs": [],
            "items": [{"id": "placeholder_item", "quantity": 1}],
        },
    })

    register_npc("opening_npc", {
        "name": "Placeholder NPC",
        "description": "A placeholder character for dialogue testing.",
        "image": None,
        "dialogue": "opening_npc_dialogue",
        "profile": {
            "stats": {"strength": 1, "knowledge": 2, "willpower": 2},
            "buffs": [{"id": "steady", "name": "Steady", "stat_modifiers": {"willpower": 1}}],
            "debuffs": [],
            "items": [{"id": "npc_token", "quantity": 1}],
        },
    })

    register_monster("opening_monster", {
        "name": "Placeholder Monster",
        "description": "A placeholder monster encounter.",
        "image": None,
        "profile": {
            "stats": {"strength": 3, "knowledge": 1, "willpower": 2},
            "buffs": [],
            "debuffs": [{"id": "wounded", "name": "Wounded", "stat_modifiers": {"strength": -1}}],
            "items": [{"id": "monster_scale", "quantity": 1}],
        },
    })

    register_dialogue("opening_npc_dialogue", {
        "speaker": "Placeholder NPC",
        "text": "Placeholder dialogue.",
        "choices": [
            {"text": "Continue", "result": "continue", "conditions": {}},
        ],
    })
