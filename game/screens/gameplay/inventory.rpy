# Item picture, or a plain box while the file is missing.
screen item_picture(item, size):
    if item["image"] and renpy.loadable(item["image"]):
        add item["image"] xysize (size, size) fit "contain" align (0.5, 0.5)
    else:
        text "?" style "ui_title_text" align (0.5, 0.5)

# The bag: one square per item on the left, the chosen item on the right.
screen inventory_screen():
    tag option_window
    modal True
    zorder 220

    default selected_id = None

    $ bag = [entry for entry in get_inventory_items() if get_item(entry["id"])]
    $ bag_ids = [entry["id"] for entry in bag]
    $ shown_id = selected_id if selected_id in bag_ids else (bag_ids[0] if bag_ids else None)

    add "#0d0b12a0"

    frame:
        xalign 0.5
        ypos 112
        xysize (1040, 580)
        background Solid("#1c2934")
        padding (28, 20)

        text "Túi đồ" style "ui_title_text" size 28

        textbutton "×":
            xalign 1.0
            yoffset -8
            text_size 30
            action Hide("inventory_screen")

        vpgrid:
            ypos 56
            cols 4
            spacing 10
            xysize (510, 470)
            mousewheel True
            draggable len(bag) > 16

            for entry in bag:
                $ item = get_item(entry["id"])
                button:
                    id "bag_" + entry["id"]
                    xysize (118, 110)
                    padding (0, 0)
                    background Solid("#e8623f" if entry["id"] == shown_id else "#344654")
                    hover_background Solid("#ffb27a")
                    action SetScreenVariable("selected_id", entry["id"])
                    alt item["name"]

                    frame:
                        align (0.5, 0.5)
                        xysize (112, 104)
                        padding (0, 0)
                        background Solid("#17212b")
                        use item_picture(item, 92)

                        if entry["quantity"] > 1:
                            frame:
                                align (1.0, 1.0)
                                background Solid("#101820ee")
                                padding (7, 1)
                                text ("×%d" % entry["quantity"]) style "ui_body_text" size 17

            for empty_slot in range(max(0, 16 - len(bag))):
                add Solid("#17212b80", xysize=(118, 110))

        if shown_id:
            $ item = get_item(shown_id)
            $ effect_lines = get_item_effect_lines(item)

            vbox:
                xpos 540
                ypos 56
                xsize 444
                spacing 9

                frame:
                    xysize (444, 190)
                    padding (0, 0)
                    background Solid("#17212b")
                    use item_picture(item, 176)

                text item["name"] style "ui_heading_text" size 22 substitute False
                text ITEM_TYPE_NAMES[item["item_type"]] style "ui_muted_text"
                text item["description"] style "ui_body_text" size 18 substitute False

                for line in effect_lines:
                    text ("• " + line) style "ui_body_text" size 17 color "#ffb27a" substitute False

                if get_item_heal_value(shown_id):
                    textbutton "Dùng":
                        id "bag_use"
                        background Solid("#344654")
                        hover_background Solid("#456078")
                        insensitive_background Solid("#26323c")
                        padding (28, 6)
                        sensitive can_use_item(shown_id)
                        action Function(use_item, shown_id)
                    if get_hp() >= get_max_hp():
                        text "HP đang đầy." style "ui_muted_text"
        else:
            text "Túi trống." style "ui_muted_text" xpos 540 ypos 60

    key "game_menu" action Hide("inventory_screen")
