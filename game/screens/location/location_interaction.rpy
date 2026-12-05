screen location_interaction_screen():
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
                text "Interactions" style "ui_title_text"
                null width 1 xfill True
                textbutton "×" action Hide("location_interaction_screen")

            $ interactions = get_available_interactions()

            if interactions:
                for interaction in interactions:
                    textbutton interaction["name"]:
                        action [Function(complete_interaction, interaction["id"]), Hide("location_interaction_screen")]
            else:
                text "No interactions available." style "ui_muted_text"

            textbutton "Close" action Hide("location_interaction_screen")
