screen action_menu():
    tag option_window

    use ui_option_window("Actions", Hide("action_menu")):
        $ available_actions = get_location_actions()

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
            text "No actions available in this location." style "ui_muted_text"
