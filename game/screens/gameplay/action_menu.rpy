screen action_menu():
    tag option_window

    use ui_option_window("Actions", Hide("action_menu")):
        $ available_actions = get_location_actions()

        # Free in every location: costs no round and triggers no event.
        textbutton "Nhìn quanh":
            xfill True
            action [
                Hide("action_menu"),
                SetVariable("location_intro_page", 0),
                # The description may still be open; then closing the menu is enough.
                If(
                    renpy.get_screen("location_intro_screen") is None,
                    Function(review_location),
                ),
            ]
        text "Xem lại mô tả nơi này. Miễn phí, không tốn lượt." style "ui_muted_text" size 13

        if available_actions:
            vbox:
                spacing 6
                xfill True

                for action_data in available_actions:
                    $ test_requirement = get_action_test_requirement(action_data)
                    textbutton action_data["name"]:
                        xfill True
                        action [
                            Hide("action_menu"),
                            Call("run_location_action", action_data["id"]),
                        ]
                    if action_data.get("risk_text"):
                        text action_data["risk_text"] style "ui_muted_text" size 13
                    if test_requirement:
                        text "[test_requirement['stat_name']] [test_requirement['stat_value']][test_requirement['bonus_text']]  |  Độ khó [test_requirement['difficulty']]" style "ui_muted_text" size 13
                        if test_requirement["hint"]:
                            text test_requirement["hint"] style "ui_muted_text" size 13
        else:
            text "Ngoài ra không có gì để làm ở đây." style "ui_muted_text"
