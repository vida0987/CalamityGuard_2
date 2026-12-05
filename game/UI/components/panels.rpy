screen ui_panel(title=None, width=520):
    frame:
        background '#1c2934'
        padding (24, 20)
        xsize width

        vbox:
            spacing 16
            if title:
                text title style "ui_title_text"

            transclude
