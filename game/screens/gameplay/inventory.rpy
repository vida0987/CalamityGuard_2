screen inventory_screen():
    tag option_window

    use ui_option_window("Inventory", Hide("inventory_screen"), width=520):
        if get_inventory():
            viewport:
                ymaximum 280
                mousewheel True
                scrollbars "vertical"

                vbox:
                    spacing 8
                    for entry in get_inventory():
                        $ item = get_item(entry["id"])
                        if item:
                            textbutton "[item['name']] — [entry['quantity']]":
                                xfill True
                                action NullAction()
                                text_style "ui_body_text"
        else:
            text "No items." style "ui_muted_text"
