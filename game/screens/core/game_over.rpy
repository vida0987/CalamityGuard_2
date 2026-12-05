screen game_over():
    modal True

    frame:
        align (0.5, 0.5)
        background '#1c2934'
        padding (24, 20)
        xsize 480

        vbox:
            spacing 10
            text "Game Over" style "ui_title_text"
            textbutton "Return to Scenario Selection" action Jump("scenario_selection")
            textbutton "Main Menu" action MainMenu(confirm=True)
