init 0 python:
    register_event("opening_event", {
        "name": "Opening Placeholder Event",
        "conditions": {"location": "opening_location"},
        "repeatable": False,
        "result": None,
    })
