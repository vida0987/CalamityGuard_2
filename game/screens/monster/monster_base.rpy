screen monster_base_screen(monster_id):
    modal True
    zorder 170

    $ monster = get_monster(monster_id)

    frame:
        align (0.5, 0.5)
        background '#1c2934'
        padding (24, 20)
        xsize 520

        vbox:
            spacing 10
            if monster:
                hbox:
                    xfill True
                    text monster["name"] style "ui_title_text"
                    null width 1 xfill True
                    textbutton "×" action Return()
                text monster["description"] style "ui_muted_text"

                text "Challenge the monster with a Strength test." style "ui_body_text"
                textbutton "Attempt Strength test" action Return("challenge")
            else:
                text "Unknown monster" style "ui_muted_text"

            textbutton "Close" action Return()
