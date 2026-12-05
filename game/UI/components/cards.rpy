screen ui_card(title, description="", width=360):
    frame:
        background '#1c2934'
        padding (16, 14)
        xsize width

        vbox:
            spacing 8
            text title style "ui_heading_text"
            if description:
                text description style "ui_muted_text"

            transclude
