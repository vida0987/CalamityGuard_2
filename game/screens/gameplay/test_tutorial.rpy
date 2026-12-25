# Page 1 explains stat tests, page 2 time, random events and fights.
# Card odds, round counts and weapons come from the live data, so they stay correct if it changes.
screen test_tutorial_screen(close_action):
    modal True
    zorder 240
    default page = 1

    add Solid("#000000b0")

    frame:
        align (0.5, 0.5)
        background Solid("#1c2934")
        padding (32, 24)
        xsize 1000

        vbox:
            spacing 10

            if page == 1:
                text "Bài test hoạt động thế nào" style "ui_title_text" size 28

                text "1. Mỗi bài test so một chỉ số với độ khó" style "ui_heading_text" size 20
                text "Knowledge: tìm tòi, suy luận.   Strength: phá đồ, đánh nhau.   Willpower: ký ức, nỗi sợ." style "ui_body_text" size 17

                text "2. Rút ngẫu nhiên một lá bài" style "ui_heading_text" size 20
                $ guide_cards = list(get_card_pool())
                hbox:
                    xalign 0.5
                    for card_id in guide_cards:
                        vbox:
                            xsize 930 // len(guide_cards)
                            spacing 2
                            add get_card_face(card_id, 78) xalign 0.5
                            text get_test_card(card_id)["description"] style "ui_body_text" size 16 xalign 0.5 text_align 0.5
                            text ("%g%%" % (get_card_probability(card_id) * 100)) style "ui_muted_text" size 16 xalign 0.5

                text "3. Cộng điểm" style "ui_heading_text" size 20
                text "Chỉ số + điểm cộng từ manh mối và vật phẩm + lá bài. Bằng hoặc cao hơn độ khó là đạt." style "ui_body_text" size 17
                text "Ví dụ: Willpower 5, rút lá +1 được 6 điểm. Độ khó 5 thì đạt, độ khó 7 thì không." style "ui_muted_text" size 17
                text "Thiếu điểm thì đi tìm manh mối hoặc vật phẩm trước." style "ui_body_text" size 17

                textbutton "Tiếp theo":
                    xalign 0.5
                    action SetScreenVariable("page", 2)

            else:
                text "Thời gian, sự kiện và đánh quái" style "ui_title_text" size 28

                text "1. Thời gian" style "ui_heading_text" size 20
                text "Bạn có [get_max_rounds()] lượt. Mỗi hành động tốn 1 lượt, kể cả khi thất bại. Đi sang địa điểm khác cũng tốn 1 lượt." style "ui_body_text" size 17
                text "Hết lượt hoặc hết HP là chết. Nhìn quanh, mở túi đồ và dùng thuốc không tốn lượt." style "ui_body_text" size 17

                text "2. Sự kiện ngẫu nhiên" style "ui_heading_text" size 20
                $ hazard_rules = get_hazard_config()
                if hazard_rules:
                    text "Cứ [hazard_rules['interval']] lượt có một sự kiện xảy ra ở nơi bạn đang đứng, kể cả khi vừa bước vào." style "ui_body_text" size 17
                text "Mỗi nơi có sự kiện riêng: có nơi cho bạn làm bài test để tránh, có nơi bạn mất HP ngay." style "ui_body_text" size 17

                text "3. Đánh quái" style "ui_heading_text" size 20
                text "Có quái trong phòng thì bạn chỉ có thể đánh, đẩy nó đi, hoặc chạy." style "ui_body_text" size 17
                text "Đánh trúng thì quái mất máu theo vũ khí. Nếu nó còn sống sau lượt của bạn, nó sẽ đánh trả." style "ui_body_text" size 17
                text "Đẩy đi chỗ khác: không gây sát thương, quái sang phòng kề bên và chờ ở đó. Vũ khí không giúp khi đẩy." style "ui_body_text" size 17
                text "Chạy khỏi phòng: tốn 1 lượt, chắc chắn thoát, nhưng quái vẫn ở lại phòng đó." style "ui_body_text" size 17
                text "Giết được quái thì sự kiện kế tiếp bị bỏ qua. Không dùng được thuốc giữa trận." style "ui_body_text" size 17

                text "Vũ khí" style "ui_heading_text" size 20
                for weapon in [dict(UNARMED, name="Tay không")] + [dict(item["weapon"], name=item["name"]) for item in ITEM_REGISTRY.values() if item.get("weapon")]:
                    hbox:
                        text weapon["name"] style "ui_body_text" size 17 min_width 230
                        text "%d sát thương" % weapon["damage"] style "ui_muted_text" size 17 min_width 200
                        text ("+%d Strength khi đánh" % weapon["hit_bonus"] if weapon["hit_bonus"] else "Không cộng Strength khi đánh") style "ui_muted_text" size 17
                for item in [item for item in ITEM_REGISTRY.values() if item.get("throwable")]:
                    hbox:
                        text item["name"] style "ui_body_text" size 17 min_width 230
                        text "%d sát thương" % item["throwable"]["damage"] style "ui_muted_text" size 17 min_width 200
                        text "Luôn trúng, dùng một lần" style "ui_muted_text" size 17

                hbox:
                    xalign 0.5
                    spacing 60
                    textbutton "Trang trước" action SetScreenVariable("page", 1)
                    textbutton "Đã hiểu" action close_action
