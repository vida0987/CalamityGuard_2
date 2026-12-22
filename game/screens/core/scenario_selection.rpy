label scenario_selection:
    call screen scenario_selection
    return

screen scenario_selection():
    tag menu

    add Solid('#101820')

    frame:
        align (0.5, 0.5)
        padding (40, 40)

        vbox:
            spacing 16

            text 'Scenario Selection' size 42 xalign 0.5

            for scenario in get_enabled_scenarios():
                $ status = check_scenario_status(scenario["id"])

                vbox:
                    spacing 6

                    text scenario["name"] size 28
                    text scenario["description"] size 18
                    text "Status: [status]" size 16

                    textbutton "Start" action [
                        Function(start_scenario, scenario["id"]),
                        Hide("scenario_selection"),
                        Jump("start_selected_scenario"),
                    ]

            textbutton 'Back to Main Menu' action MainMenu(confirm=True)
