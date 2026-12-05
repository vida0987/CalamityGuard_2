screen npc_dialogue_screen(character_id):
    modal True
    zorder 170

    $ character = get_character(character_id)
    $ dialogue = get_dialogue(character["dialogue"]) if character and character["dialogue"] else None

    frame:
        align (0.5, 0.5)
        background '#1c2934'
        padding (24, 20)
        xsize 560

        vbox:
            spacing 10

            if character:
                hbox:
                    xfill True
                    text character["name"] style "ui_title_text"
                    null width 1 xfill True
                    textbutton "×" action Return()
                text character["description"] style "ui_muted_text"

                if dialogue:
                    text dialogue["text"] style "ui_body_text"
                    for choice in get_visible_dialogue_choices(dialogue["id"]):
                        textbutton choice["text"]:
                            action [Function(record_dialogue, dialogue["id"]), Return(choice.get("result"))]
            else:
                text "Unknown character" style "ui_muted_text"

            textbutton "Close" action Return()
