screen journal_screen():
    tag option_window
    modal True
    zorder 220

    frame:
        align (0.5, 0.5)
        background '#1c2934'
        padding (24, 20)
        xsize 560

        vbox:
            spacing 10

            hbox:
                xfill True
                text "Journal" style "ui_title_text"
                null width 1 xfill True
                textbutton "×" action Hide("journal_screen")

            $ clues = get_journal_entries()

            if clues:
                viewport:
                    ysize 300
                    mousewheel True
                    scrollbars "vertical"
                    vscrollbar_xsize 8
                    vscrollbar_base_bar Solid("#101820")
                    vscrollbar_thumb Solid("#5a7384")

                    vbox:
                        spacing 10
                        for clue in clues:
                            frame:
                                background '#243440'
                                padding (14, 12)
                                xsize 500

                                vbox:
                                    text clue["name"] style "ui_heading_text"
                                    text clue["description"] style "ui_muted_text"
            else:
                text "No clues collected." style "ui_muted_text"

            textbutton "Close" action Hide("journal_screen")
