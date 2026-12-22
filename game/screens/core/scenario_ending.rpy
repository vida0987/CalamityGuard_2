screen scenario_ending(title, message):
    tag menu
    modal True
    zorder 600

    add Solid("#101820")

    frame:
        align (0.5, 0.5)
        padding (40, 36)
        xsize 760

        vbox:
            spacing 20
            xfill True

            text title size 36 xalign 0.5
            text message size 22 xalign 0.5 text_align 0.5

            textbutton "Về chọn kịch bản":
                xalign 0.5
                action Return()
