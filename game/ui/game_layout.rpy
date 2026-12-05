screen game_layout():
    zorder 10

    fixed:
        xfill True
        yfill True

        frame:
            xalign 0.0
            xsize config.screen_width * 0.16
            yfill True
            background Solid("#15110ee6")
            padding (20, 28)
            use character_panel

        frame:
            xalign 1.0
            xsize config.screen_width * 0.16
            yfill True
            background Solid("#15110ee6")
            padding (20, 28)
            use inventory_panel
