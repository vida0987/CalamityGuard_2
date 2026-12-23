# Small window for random events: title, picture, text, then one button per option.
# options: list of (label, value); the chosen value is returned.
screen event_window(hazard, body, options, note=None, monster=None):
    modal True
    zorder 180

    $ event_image = "assets/images/events/" + hazard.get("image", hazard["id"] + ".png")

    frame:
        xalign 0.5
        ypos 122
        background Solid("#1c2934")
        padding (24, 14)
        xsize 760

        vbox:
            spacing 8

            text hazard["title"] style "ui_title_text" size 26 xalign 0.5

            if renpy.loadable(event_image):
                add event_image xysize (560, 170) fit "cover" xalign 0.5
            else:
                # Placeholder until the event has its own picture.
                frame:
                    xalign 0.5
                    xysize (560, 170)
                    background Solid("#101820")
                    text "Ảnh sự kiện" style "ui_muted_text" align (0.5, 0.5)

            if monster:
                $ monster_health = get_monster_health(monster["id"])
                hbox:
                    xalign 0.5
                    spacing 12
                    text "Máu quái" style "ui_muted_text" yalign 0.5
                    bar:
                        value StaticValue(monster_health, monster["health"])
                        left_bar Solid("#b94a48")
                        right_bar Solid("#101820")
                        xysize (320, 12)
                        yalign 0.5
                    text "[monster_health]/[monster['health']]" style "ui_muted_text" yalign 0.5

            text body style "ui_body_text" size 18 substitute False

            if note:
                text note style "ui_muted_text"

            for option_label, option_value in options:
                textbutton option_label:
                    xfill True
                    background Solid("#344654")
                    hover_background Solid("#456078")
                    padding (12, 5)
                    text_size 18
                    text_xalign 0.5
                    action Return(option_value)
