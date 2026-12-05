transform combat_enemy:
    xalign 0.5
    yalign 0.55
    zoom 0.8


screen combat_actions(can_run=True):
    modal True
    zorder 20

    fixed:
        xpos config.screen_width * 0.16
        xsize config.screen_width * 0.68
        yfill True

        vbox:
            xalign 0.5
            yalign 0.69
            spacing 9

            frame:
                xalign 0.5
                background Solid("#120f0de0")
                padding (24, 12)
                vbox:
                    spacing 6
                    text "[loc('ui.enemy')]" xalign 0.5 size 18
                    frame:
                        xalign 0.5
                        xsize 96
                        ysize 2
                        padding (0, 0)
                        background Solid("#a34a43")
                    text "[enemy_name]" xalign 0.5 size 30
                    text "HP: [enemy_hp]   |   [loc('ui.attack')]: [enemy_damage]" xalign 0.5 size 18

        hbox:
            xfill True
            yalign 0.91
            spacing 10

            frame:
                xfill True
                ysize 94
                padding (1, 1)
                background Solid("#a34a43")
                button:
                    xfill True
                    yfill True
                    padding (8, 8)
                    background Solid("#281716")
                    hover_background Solid("#512321")
                    action Return("attack")
                    vbox:
                        xalign 0.5
                        yalign 0.5
                        spacing 5
                        text "A" xalign 0.5 size 23
                        text "ATTACK" xalign 0.5 size 18

            frame:
                xfill True
                ysize 94
                padding (1, 1)
                background Solid("#594f49")
                button:
                    xfill True
                    yfill True
                    padding (8, 8)
                    background Solid("#1d1a18")
                    hover_background Solid("#302a26")
                    sensitive False
                    action NullAction()
                    vbox:
                        xalign 0.5
                        yalign 0.5
                        spacing 5
                        text "I" xalign 0.5 size 23
                        text "ITEM" xalign 0.5 size 18

            frame:
                xfill True
                ysize 94
                padding (1, 1)
                background Solid("#594f49")
                button:
                    xfill True
                    yfill True
                    padding (8, 8)
                    background Solid("#1d1a18")
                    hover_background Solid("#302a26")
                    sensitive False
                    action NullAction()
                    vbox:
                        xalign 0.5
                        yalign 0.5
                        spacing 5
                        text "S" xalign 0.5 size 23
                        text "SKILL" xalign 0.5 size 18

            frame:
                xfill True
                ysize 94
                padding (1, 1)
                background Solid("#594f49")
                button:
                    xfill True
                    yfill True
                    padding (8, 8)
                    background Solid("#1d1a18")
                    hover_background Solid("#302a26")
                    sensitive False
                    action NullAction()
                    vbox:
                        xalign 0.5
                        yalign 0.5
                        spacing 5
                        text "D" xalign 0.5 size 23
                        text "DEFEND" xalign 0.5 size 18

        if can_run:
            textbutton "[loc('dialogue.combat.run')]":
                xalign 0.98
                yalign 0.98
                action Return("escape")


screen combat_attack_options():
    modal True
    zorder 30

    frame:
        xalign 0.5
        yalign 0.5
        background Solid("#120f0df2")
        padding (28, 22)

        vbox:
            spacing 12
            text "[loc('ui.attack')]" xalign 0.5 size 20
            textbutton "[loc('dialogue.combat.punch')]":
                xfill True
                action Return("punch")
            if has_item("knife"):
                textbutton "[loc('dialogue.combat.use_knife')]":
                    xfill True
                    action Return("knife")
            if has_item("light_charm"):
                textbutton "[loc('dialogue.combat.use_light_charm')]":
                    xfill True
                    action Return("light_charm")
