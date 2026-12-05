init 0 python:
    register_location("opening_location", {
        "name": "Placeholder Location",
        "description": "Hi, you are at Placeholder Location 1.",
        "intro": "Hi, you are at Placeholder Location 1.",
        "background": None,
        "interactions": ["opening_examine", "opening_collect_item", "opening_collect_clue"],
        "characters": ["opening_npc"],
        "events": ["opening_event"],
        "navigation": ["opening_second_location", "opening_third_location"],
    })

    register_location("opening_second_location", {
        "name": "Second Placeholder Location",
        "description": "Hi, you are at Placeholder Location 2.",
        "intro": "Hi, you are at Placeholder Location 2.",
        "background": None,
        "interactions": [],
        "characters": ["opening_monster"],
        "events": [],
        "navigation": ["opening_location", "opening_third_location"],
    })

    register_location("opening_third_location", {
        "name": "Third Placeholder Location",
        "description": "Hi, you are at Placeholder Location 3.",
        "intro": "Hi, I'm Placeholder 3. This is a deliberately long location introduction for testing the visual-novel dialogue box. The text should appear at the bottom of the screen and continue onto another page when needed.{p}Click to continue reading. This paragraph is still part of the same placeholder introduction. It repeats the simple location description without adding story, characters, or interactions that haven't been provided.{p}This is another page of placeholder text. The dialogue window should stay in its usual place while the text advances one page at a time when you click.{p}Final placeholder page. You are still at Placeholder Location 3. The text ends here, and normal gameplay can continue afterward.",
        "background": None,
        "interactions": [],
        "characters": [],
        "events": [],
        "navigation": ["opening_location", "opening_second_location"],
    })
