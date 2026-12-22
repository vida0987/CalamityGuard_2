screen npc_base_screen():
    modal True
    zorder 170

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
                textbutton "×" action Return(None)

            $ characters = get_available_characters()

            if characters:
                for character in characters:
                    textbutton character["name"]:
                        xfill True
                        action Return(character["id"])
            else:
                text "No characters here." style "ui_muted_text"

            textbutton "Close" action Return(None)
