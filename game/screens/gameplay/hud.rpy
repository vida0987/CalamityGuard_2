screen gameplay_hud():
    zorder 100

    frame:
        align (0.02, 0.03)
        background '#101820dd'
        padding (12, 8)

        hbox:
            spacing 10

            use character_profile_panel(character_id="player")

            textbutton "MAP":
                yalign 0.5
                action Show("location_screen")

            textbutton "ACTIONS":
                yalign 0.5
                action ToggleScreen("action_menu")

            textbutton "INVENTORY":
                yalign 0.5
                action Show("inventory_screen")
