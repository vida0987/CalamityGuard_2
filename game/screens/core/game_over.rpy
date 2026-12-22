screen game_over():
    modal True
    zorder 500

    frame:
        align (0.5, 0.5)
        background '#1c2934'
        padding (24, 20)
        xsize 480

        vbox:
            spacing 10
            text "You have died" style "ui_title_text"
            text get_death_reason_text() style "ui_body_text"
            text "Death Count: [get_death_count()]" style "ui_muted_text"
            textbutton "Respawn" action [
                Hide("game_over"),
                Jump("respawn_after_death"),
            ]
            textbutton "Main Menu" action MainMenu(confirm=True)
