screen ui_option_window(title, close_action, width=760):
    modal True
    zorder 150

    frame:
        xpos 0.02
        ypos 0.14
        background '#101820ee'
        padding (20, 16)
        xminimum width
        xmaximum 1230
        ymaximum 450

        vbox:
            spacing 10
            xfill True

            hbox:
                xfill True
                text title style "ui_heading_text"
                null width 1 xfill True
                textbutton "×" action close_action

            transclude
