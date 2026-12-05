screen character_profile_panel(character_id):
    $ character = get_character(character_id)
    $ profile = get_character_profile(character_id)

    if character and profile:
        frame:
            background '#243440'
            padding (8, 6)

            hbox:
                spacing 8
                yalign 0.5

                vbox:
                    spacing 4
                    text character["name"] style "ui_heading_text" size 18

                vbox:
                    spacing 4
                    hbox:
                        spacing 6
                        text "HP" style "ui_muted_text" size 14
                        bar:
                            value profile["vitals"]["health"]
                            range profile["vitals"]["max_health"]
                            xsize 150
                            ysize 12
                            left_bar Solid("#b84a4a")
                            right_bar Solid("#3a2830")
                            thumb None
                        text "[profile['vitals']['health']]/[profile['vitals']['max_health']]" style "ui_muted_text" size 14

                    hbox:
                        spacing 6
                        text "Will" style "ui_muted_text" size 14
                        bar:
                            value profile["vitals"]["willpower"]
                            range profile["vitals"]["max_willpower"]
                            xsize 150
                            ysize 12
                            left_bar Solid("#558bd1")
                            right_bar Solid("#26364a")
                            thumb None
                        text "[profile['vitals']['willpower']]/[profile['vitals']['max_willpower']]" style "ui_muted_text" size 14
