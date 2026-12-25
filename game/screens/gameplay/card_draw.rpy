init python:
    CARD_IMAGES = "assets/images/ui/cards/"

    def get_card_face(card_id, width=180):
        # A card front: a number, an icon, or both (icon small, under the number). Drawn at 180x260, then scaled.
        card = get_test_card(card_id)
        color = card["color"]
        symbol = get_card_symbol(card)
        icon = CARD_IMAGES + card.get("icon", "") + ".svg"
        parts = [
            Transform(CARD_IMAGES + "front.svg", xysize=(180, 260)),
            Transform(CARD_IMAGES + "frame.svg", xysize=(180, 260), matrixcolor=TintMatrix(color)),
        ]
        has_icon = "icon" in card and renpy.loadable(icon)
        if has_icon:
            size = 48 if symbol else 104
            parts.append(Transform(icon, xysize=(size, size), matrixcolor=TintMatrix(color), align=(0.5, 0.76 if symbol else 0.5)))
        if symbol:
            parts.append(Text(symbol, size=84, color=color, bold=True, align=(0.5, 0.42 if has_icon else 0.5)))
        return Transform(Fixed(*parts, xysize=(180, 260)), zoom=width / 180.0)

    def get_card_back():
        return Transform(CARD_IMAGES + "back.svg", xysize=(180, 260))

    CARD_FIRST_DEAL = 0.5   # seconds spent shuffling
    CARD_DEAL_GAP = 0.55    # between two cards of the same test

# The deck loosens twice, like a shuffle.
transform card_shuffle(shift):
    align (0.5, 0.5) xoffset 0 rotate 0
    block:
        ease 0.12 xoffset shift rotate shift * 0.25
        ease 0.12 xoffset 0 rotate 0
        repeat 2

# Face down, from the deck to its place, then turned on its edge.
transform card_deal(start_x, end_x, y, delay):
    anchor (0.5, 0.5) pos (start_x, y) xzoom 1.0 alpha 1.0
    pause delay
    parallel:
        ease 0.42 xpos end_x
    parallel:
        easeout 0.21 yoffset -46
        easein 0.21 yoffset 0
    easein 0.13 xzoom 0.0
    alpha 0.0

transform card_reveal(x, y, delay):
    anchor (0.5, 0.5) pos (x, y) xzoom 0.0 zoom 1.0 alpha 0.0
    pause delay + 0.55
    alpha 1.0
    easeout 0.15 xzoom 1.0
    easeout 0.1 zoom 1.14
    easein 0.14 zoom 1.0

transform card_text_in:
    alpha 0.0 yoffset 10
    easeout 0.2 alpha 1.0 yoffset 0

# Plays a test that run_stat_test has already decided. One click skips to the end, the next one leaves.
screen card_draw(result):
    modal True
    zorder 230

    default done = False
    default faces = [get_card_face(card_id) for card_id in result["drawn_cards"]]
    default backs = [get_card_back() for card_id in result["drawn_cards"]]
    default deck = [get_card_back() for number in range(5)]

    $ deck_x = max(120, 410 - 100 * len(faces))
    $ card_x = [640 + int(200 * (index - (len(faces) - 1) / 2.0)) for index in range(len(faces))]
    $ card_y = 300

    add "#0d0b12e0"

    text ("%s  ·  Độ khó %d" % (result["stat_type"].title(), result["difficulty"])) style "ui_title_text" size 28 xalign 0.5 ypos 96

    for index, card in enumerate(deck):
        fixed:
            xysize (180, 260)
            anchor (0.5, 0.5)
            pos (deck_x - index * 3, card_y - index * 3)
            add card at card_shuffle((index - 2) * 12)

    if done:
        for index, face in enumerate(faces):
            add face anchor (0.5, 0.5) pos (card_x[index], card_y)

        vbox at card_text_in:
            xalign 0.5
            ypos 478
            spacing 10
            text describe_test_outcome(result) style "ui_title_text" size 32 xalign 0.5 color ("#7fd6c2" if result["success"] else "#f0523f")
            text describe_test_score(result) style "ui_body_text" xalign 0.5 substitute False
            if result["hp_changes"]:
                text ("HP %+d" % result["hp_changes"]) style "ui_body_text" xalign 0.5
            text "Bấm để tiếp tục" style "ui_muted_text" xalign 0.5
    else:
        for index, face in enumerate(faces):
            $ delay = CARD_FIRST_DEAL + index * CARD_DEAL_GAP
            add backs[index] at card_deal(deck_x - 12, card_x[index], card_y, delay)
            add face at card_reveal(card_x[index], card_y, delay)
        timer CARD_FIRST_DEAL + (len(faces) - 1) * CARD_DEAL_GAP + 1.0 action SetScreenVariable("done", True)

    dismiss action If(done, Return(), SetScreenVariable("done", True))
