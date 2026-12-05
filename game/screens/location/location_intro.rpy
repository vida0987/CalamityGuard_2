screen location_intro_screen(location_name, pages):
    modal False
    zorder 200

    $ page_count = len(pages)
    $ page_index = location_intro_page % page_count

    window:
        xalign 0.5
        yalign 1.0
        xsize 0.96
        ysize 190
        background Solid("#101820e8")
        padding (28, 18)

        vbox:
            spacing 8

            hbox:
                xfill True
                text location_name style "ui_heading_text"

            text pages[page_index] style "ui_body_text"

            hbox:
                xfill True
                spacing 12

                textbutton "← Back":
                    action SetVariable("location_intro_page", (page_index - 1) % page_count)

                null width 1 xfill True

                text "[page_index + 1] / [page_count]" style "ui_muted_text"

                null width 1 xfill True

                textbutton "Next →":
                    action SetVariable("location_intro_page", (page_index + 1) % page_count)
