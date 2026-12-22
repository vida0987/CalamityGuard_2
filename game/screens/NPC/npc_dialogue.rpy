screen npc_interaction_screen(npc_id):
    modal True
    zorder 170
    default selected_dialogue_id = None
    default dialogue_line_index = 0

    $ npc = get_npc(npc_id)
    $ npc_image = get_npc_image(npc_id)
    $ interactions = get_npc_interactions(npc_id)
    $ dialogue_lines = get_dialogue_lines(selected_dialogue_id) if selected_dialogue_id else []
    $ line_index = min(dialogue_line_index, len(dialogue_lines) - 1) if dialogue_lines else 0

    if npc:
        frame:
            xalign 0.5
            yalign 0.18
            background '#1c2934'
            padding (24, 20)
            xsize 620

            vbox:
                spacing 10

                hbox:
                    xfill True
                    text npc["name"] style "ui_title_text"
                    null width 1 xfill True
                    textbutton "Close" action Return("close")

                if npc_image:
                    add npc_image:
                        xalign 0.5
                        ysize 220
                        fit "contain"
                else:
                    frame:
                        xalign 0.5
                        xsize 260
                        ysize 180
                        background '#344654'

                        vbox:
                            align (0.5, 0.5)
                            spacing 8
                            text "NPC" style "ui_title_text" xalign 0.5
                            text npc["name"] style "ui_muted_text" xalign 0.5

                if npc.get("description"):
                    text npc["description"] style "ui_muted_text"

                if selected_dialogue_id is None:
                    if interactions:
                        for interaction in interactions:
                            if interaction.get("type") == "dialogue":
                                $ interaction_dialogue_id = interaction.get("dialogue_id") or "__missing_dialogue__"
                                textbutton interaction.get("label", "Talk"):
                                    xfill True
                                    action [
                                        Function(record_dialogue, interaction_dialogue_id),
                                        SetScreenVariable("selected_dialogue_id", interaction_dialogue_id),
                                        SetScreenVariable("dialogue_line_index", 0),
                                    ]
                    else:
                        text "No interactions available." style "ui_muted_text"
                else:
                    text "Dialogue" style "ui_muted_text"
    else:
        frame:
            xalign 0.5
            yalign 0.18
            background '#1c2934'
            padding (24, 20)
            xsize 620

            vbox:
                spacing 10
                text "Unknown NPC" style "ui_title_text"
                textbutton "Close" action Return("close")

    if selected_dialogue_id is not None:
        window:
            xalign 0.5
            yalign 1.0
            xsize 0.96
            ysize 180
            background Solid("#101820e8")
            padding (28, 18)

            vbox:
                spacing 8
                text dialogue_lines[line_index] style "ui_body_text"

                hbox:
                    xfill True
                    text "[line_index + 1] / [len(dialogue_lines)]" style "ui_muted_text"
                    null width 1 xfill True

                    if line_index + 1 < len(dialogue_lines):
                        textbutton "Continue":
                            action SetScreenVariable("dialogue_line_index", line_index + 1)
                    else:
                        textbutton "Continue" action Return("done")
