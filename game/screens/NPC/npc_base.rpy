screen npc_base_screen():
    modal True
    zorder 160

    frame:
        align (0.5, 0.5)
        background '#1c2934'
        padding (24, 20)
        xsize 520

        vbox:
            spacing 10

            hbox:
                xfill True
                text "Characters" style "ui_title_text"
                null width 1 xfill True
                textbutton "×" action Hide("npc_base_screen")

            $ characters = get_available_characters()

            if characters:
                for character in characters:
                    textbutton character["name"]:
                        action Show("npc_dialogue_screen", character_id=character["id"])
            else:
                text "No characters here." style "ui_muted_text"

            textbutton "Close" action Hide("npc_base_screen")
