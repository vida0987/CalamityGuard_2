screen location_intro_screen(location_name, pages, dismiss_on_continue=False):
    modal False
    zorder 200

    $ page_count = len(pages)
    $ page_index = location_intro_page % page_count

    # Out of the way while the map is open; it comes back, on the same page, when the map closes.
    if not renpy.get_screen("location_screen"):
        window:
            id "location_intro_window"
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

                text ("Bấm để tiếp tục" + ("  %d/%d" % (page_index + 1, page_count) if page_count > 1 else "")) style "ui_muted_text" xalign 1.0

        # A click anywhere outside a button shows the next page, or closes the description after the last one.
        dismiss:
            modal False
            if page_index + 1 < page_count:
                action SetVariable("location_intro_page", page_index + 1)
            elif dismiss_on_continue:
                action [Hide("location_intro_screen"), Return()]
            else:
                action Hide("location_intro_screen")
