screen location_screen():
    tag option_window

    if current_location_id:
        $ location = get_location(current_location_id)
    else:
        $ location = None

    if location:
        $ map_title = "Map — " + location["name"]
        use ui_option_window(map_title, Hide("location_screen"), width=520):
            text location["description"] style "ui_muted_text"

            text "Đi tới (mỗi lần tốn 1 lượt, còn [get_remaining_rounds()] lượt):" style "ui_muted_text"
            for destination in get_location_navigation():
                $ destination_data = get_location(destination)
                if destination_data:
                    textbutton destination_data["name"]:
                        xfill True
                        action [
                            Hide("location_screen"),
                            Call("travel_to_location", destination),
                        ]
    else:
        use ui_option_window("Map", Hide("location_screen"), width=520):
            text "No current location." style "ui_muted_text"
