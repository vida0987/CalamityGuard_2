screen location_intro_screen(location_name, pages, dismiss_on_continue=False):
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
                    id "location_intro_back"
                    sensitive page_index > 0
                    action SetVariable("location_intro_page", page_index - 1)

                null width 1 xfill True

                text "[page_index + 1] / [page_count]" style "ui_muted_text"

                null width 1 xfill True

                if page_index + 1 < page_count:
                    textbutton "Next →":
                        action SetVariable("location_intro_page", page_index + 1)
                elif dismiss_on_continue:
                    textbutton "Continue →":
                        id "location_intro_continue"
                        action [Hide("location_intro_screen"), Return()]
                else:
                    textbutton "Close":
                        action Hide("location_intro_screen")
