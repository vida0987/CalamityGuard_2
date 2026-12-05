screen action_menu():
    tag option_window

    use ui_option_window("Hành động", Hide("action_menu")):
        vbox:
            spacing 6
            xfill True

            textbutton "Thử bài test — tìm clue":
                xfill True
                action [Hide("action_menu"), Call("opening_action_clue_test")]

            textbutton "Tương tác với NPC":
                xfill True
                action [Hide("action_menu"), Call("opening_action_npc")]

            textbutton "Tương tác với quái vật":
                xfill True
                action [Hide("action_menu"), Call("opening_action_monster")]

            textbutton "Kết thúc":
                xfill True
                action [Hide("action_menu"), Call("opening_action_end")]
