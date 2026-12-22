# Explains stat tests. Card odds come from the live pool, so they stay correct if it changes.
screen test_tutorial_screen(close_action):
    modal True
    zorder 240

    add Solid("#000000b0")

    frame:
        align (0.5, 0.5)
        background Solid("#1c2934")
        padding (32, 24)
        xsize 1000

        vbox:
            spacing 10

            text "Bài test hoạt động thế nào" style "ui_title_text" size 28

            text "1. Mỗi bài test so một chỉ số với độ khó" style "ui_heading_text" size 20
            text "Knowledge: tìm tòi, suy luận.   Strength: phá đồ, đánh nhau.   Willpower: ký ức, nỗi sợ." style "ui_body_text" size 17

            text "2. Rút ngẫu nhiên một lá bài" style "ui_heading_text" size 20
            for card_id in get_card_pool():
                $ card = get_test_card(card_id)
                $ card_percent = "%g%%" % (get_card_probability(card_id) * 100)
                hbox:
                    text card["name"] style "ui_body_text" size 17 min_width 230
                    text card["description"] style "ui_muted_text" size 17 min_width 420
                    text card_percent style "ui_body_text" size 17

            text "3. Cộng điểm" style "ui_heading_text" size 20
            text "Chỉ số + điểm cộng từ manh mối và vật phẩm + lá bài. Bằng hoặc cao hơn độ khó là đạt." style "ui_body_text" size 17
            text "Ví dụ: Willpower 5, rút lá Thuận lợi (+1) được 6 điểm. Độ khó 5 thì đạt, độ khó 7 thì không." style "ui_muted_text" size 17

            text "4. Cần nhớ" style "ui_heading_text" size 20
            text "Thiếu điểm thì đi tìm manh mối hoặc vật phẩm trước. Mỗi hành động tốn 1 lượt, kể cả khi thất bại. Hết lượt hoặc hết HP là chết." style "ui_body_text" size 17

            textbutton "Đã hiểu":
                xalign 0.5
                action close_action
