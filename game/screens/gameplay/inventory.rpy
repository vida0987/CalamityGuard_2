screen inventory_screen():
    tag option_window
    zorder 220

    use ui_option_window("Inventory", Hide("inventory_screen"), width=520):
        $ inventory_items = get_inventory_items()
        if inventory_items:
            vbox:
                spacing 8
                xfill True
                for entry in inventory_items:
                    $ item = get_item(entry["id"])
                    if item:
                        textbutton "[item['name']] — [entry['quantity']]":
                            xfill True
                            action Show("item_detail_screen", item_id=item["id"])
                            text_style "ui_body_text"
                    else:
                        text "Unknown item — [entry['id']] × [entry['quantity']]" style "ui_muted_text"
        else:
            text "Inventory is empty." style "ui_muted_text"

screen item_detail_screen(item_id):
    modal True
    zorder 230

    $ item = get_item_data(item_id)
    $ quantity = get_item_quantity(item_id)

    if item:
        use ui_option_window(item["name"], Hide("item_detail_screen"), width=520):
            hbox:
                spacing 16

                if item["image"] or item["icon"]:
                    add item["image"] or item["icon"]:
                        xysize (160, 160)
                        fit "contain"
                else:
                    frame:
                        xsize 160
                        ysize 160
                        background '#344654'
                        text "ITEM" style "ui_title_text":
                            align (0.5, 0.5)

                vbox:
                    spacing 8
                    text item["description"] style "ui_body_text"
                    text "Type: [item['item_type'].title()] " style "ui_muted_text"

                    if item["stackable"]:
                        text "Quantity: [quantity]" style "ui_muted_text"

                    text "Effects:" style "ui_muted_text"
                    if item["effects"]:
                        for effect in item["effects"]:
                            if effect.get("type") == "stat_bonus":
                                $ stat_name = effect["stat"].title()
                                $ bonus_value = effect["value"]
                                text "- [stat_name] +[bonus_value]" style "ui_body_text"
                            elif effect.get("type") == "heal":
                                $ heal_value = effect["value"]
                                text "- Hồi [heal_value] HP" style "ui_body_text"
                            else:
                                text "- " + str(effect) style "ui_body_text"
                    else:
                        text "- No passive effects" style "ui_muted_text"

            if get_item_heal_value(item_id):
                textbutton "Dùng":
                    sensitive can_use_item(item_id)
                    action [
                        Function(use_item, item_id),
                        If(quantity <= 1, Hide("item_detail_screen")),
                    ]

            textbutton "Close" action Hide("item_detail_screen")
    else:
        use ui_option_window("Unknown Item", Hide("item_detail_screen"), width=520):
            text "This item could not be found." style "ui_muted_text"
