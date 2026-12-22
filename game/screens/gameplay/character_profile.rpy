screen character_profile_panel(character_id):
    $ character = get_character(character_id)

    if character and character_id == "player":
        frame:
            background '#243440'
            padding (8, 6)

            vbox:
                spacing 6

                hbox:
                    spacing 8
                    yalign 0.5
                    text character["name"] style "ui_heading_text" size 18
                    text "HP" style "ui_muted_text" size 14
                    bar:
                        value get_hp()
                        range get_max_hp()
                        xsize 180
                        ysize 14
                        left_bar Solid("#b84a4a")
                        right_bar Solid("#3a2830")
                        thumb None
                    text "[get_hp()]/[get_max_hp()]" style "ui_muted_text" size 14

                hbox:
                    spacing 12
                    xalign 0.5

                    for stat_id, icon_label in (("knowledge", "BOOK"), ("strength", "FIST"), ("willpower", "BRAIN")):
                        hbox:
                            spacing 4
                            yalign 0.5

                            frame:
                                background '#344654'
                                padding (4, 2)
                                text icon_label size 10 color "#f2f6f8"

                            text "[get_effective_character_stats('player')[stat_id]]" style "ui_body_text" size 16

                hbox:
                    spacing 12
                    xalign 0.5
                    text "Rounds [get_remaining_rounds()]/[get_max_rounds()]" style "ui_muted_text" size 13
                    text "Deaths [get_death_count()]" style "ui_muted_text" size 13
