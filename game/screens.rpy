screen say(who, what):
    style_prefix "say"

    window:
        id "window"
        xalign 0.5
        yalign 1.0
        xsize 0.96
        ysize 170
        background Solid("#101820e8")
        padding (28, 20)

        vbox:
            spacing 6
            if who is not None:
                text who id "who" style "ui_heading_text"
            text what id "what" style "ui_body_text"

screen choice(items):
    modal True

    frame:
        xalign 0.5
        yalign 0.73
        background '#101820ee'
        padding (20, 16)
        xsize 760

        vbox:
            spacing 8
            for item in items:
                textbutton item.caption:
                    xfill True
                    text_align 0.5
                    action item.action

screen main_menu():
    tag menu

    add Solid('#101820')

    vbox:
        align (0.5, 0.5)
        spacing 20

        text 'CalamityGuard 2' size 48 xalign 0.5
        textbutton 'Start Project Foundation' action Start("scenario_selection") xalign 0.5
        textbutton 'Quit' action Quit(confirm=True) xalign 0.5
