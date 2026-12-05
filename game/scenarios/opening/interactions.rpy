init 0 python:
    register_interaction("opening_examine", {
        "name": "Examine",
        "description": "Examine the placeholder location.",
        "type": "examine",
        "visible": True,
        "available": True,
        "repeatable": False,
    })

    register_interaction("opening_collect_item", {
        "name": "Collect Placeholder Item",
        "description": "Collect the placeholder item.",
        "type": "collect",
        "visible": True,
        "available": True,
        "repeatable": False,
    })

    register_interaction("opening_collect_clue", {
        "name": "Collect Placeholder Clue",
        "description": "Collect the placeholder clue.",
        "type": "collect_clue",
        "visible": True,
        "available": True,
        "repeatable": False,
    })
