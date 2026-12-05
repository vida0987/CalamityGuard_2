screen location_detail(location_id):
    modal True
    zorder 150

    $ location = get_location(location_id)

    if location:
        frame:
            align (0.5, 0.5)
            background '#1c2934'
            padding (24, 20)
            xsize 520

            vbox:
                spacing 10
                text location["name"] style "ui_title_text"
                text location["description"] style "ui_muted_text"
                textbutton "Close" action Hide("location_detail")
