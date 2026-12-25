init 0 python:
    # Monsters: (id, difficulty to hit, data). Fought in event_window until dead, pushed away, or the player dies.
    for monster_id, difficulty, monster_data in (
        ("opening_shadow_student", 5, {
            "name": "Bóng học sinh",
            "description": "Một cái bóng mặc đồng phục, không có mặt.",
            "sprite": "shadow_student.png",
            "sprite_view": (270, 405, -6),
            "health": 1,
            "damage": 1,
            "appear_text": "Một cái bóng tách khỏi góc tường. Nó mặc đồng phục như bạn, đứng như bạn, nghiêng đầu cùng lúc với bạn. Chỗ đáng lẽ là khuôn mặt chỉ có một khoảng tối.",
            "hit_text": "Nó ở ngay trước mặt bạn trước khi bạn kịp chớp mắt. Cạnh bàn đập vào sườn bạn.",
            "defeat_text": "Cái bóng vỡ ra như khói. Trong một thoáng, bạn thấy khuôn mặt nó. Bạn ước gì mình không thấy.",
            "push_text": "Bạn dồn cả người xô nó qua cửa. Tay bạn lún vào nó như lún vào nước lạnh. Tiếng bước chân đi xa, nhịp bước giống hệt của bạn.",
        }),
        ("opening_chalk_figure", 3, {
            "name": "Hình nhân bụi phấn",
            "description": "Bụi phấn kết lại thành hình người.",
            "sprite": "chalk_figure.png",
            "sprite_view": (300, 450, -8),
            "health": 2,
            "damage": 1,
            "appear_text": "Bụi phấn trên sàn cuộn lên, đứng thẳng dậy, có vai, có tay. Mỗi bước đi, nó rơi lả tả từng mảng trắng. Dưới lớp phấn có thứ gì đó màu hồng.",
            "hit_text": "Cánh tay phấn cứng như đá giáng xuống vai bạn. Bạn nếm thấy vị phấn trong miệng.",
            "defeat_text": "Nó nứt làm đôi rồi đổ sụp thành một đống bụi. Đống bụi vẫn phập phồng thêm vài nhịp.",
            "push_text": "Bạn húc nó ra khỏi phòng. Phấn dính đầy hai cánh tay bạn, và ấm. Tiếng phấn cào dọc hành lang.",
        }),
        ("opening_locker_crawler", 4, {
            "name": "Thứ trong tủ",
            "description": "Một thứ có quá nhiều khớp tay.",
            "sprite": "locker_crawler.png",
            "sprite_view": (340, 227, -14),
            "health": 3,
            "damage": 1,
            "appear_text": "Một cánh tủ hé mở. Một bàn tay thò ra, rồi một khuỷu tay, rồi thêm một khuỷu tay nữa. Thứ đó bò xuống sàn, xoay từng khớp một, cho tới khi quay về phía bạn.",
            "hit_text": "Nó siết lấy cổ chân bạn và kéo. Đầu bạn đập xuống sàn. Bàn tay nó mềm và ấm.",
            "defeat_text": "Nó co rúm lại, gập từng khớp một rồi rút vào tủ. Cánh tủ khép lại. Bên trong có tiếng khóc rất nhỏ.",
            "push_text": "Bạn lấy ghế chặn nó, rồi đẩy từng chút một qua cửa. Nó đi, chậm rãi, như thể chính nó muốn thế.",
        }),
        ("opening_night_rat", 4, {
            "name": "Chuột Đêm",
            "description": "Một con chuột to bằng con mèo, mắt đỏ rực.",
            "sprite": "night_rat.png",
            "health": 1,
            "damage": 1,
            "appear_text": "Có tiếng gặm trong góc tối, đều đặn, như đang đếm. Rồi tiếng gặm ngừng lại. Hai đốm đỏ sáng lên, cách nhau quá xa so với mắt một con chuột. Nó to bằng con mèo, và nó không bỏ chạy.",
            "hit_text": "Nó lao tới trước khi bạn kịp nhìn. Răng nó cắm vào bắp chân bạn rồi giật ra.",
            "defeat_text": "Nó đổ xuống, chân còn cào thêm vài nhịp. Hai đốm đỏ tắt đi, từng bên một. Trong miệng nó có một mẩu vải đồng phục.",
            "push_text": "Bạn dồn nó vào góc rồi hất nó qua cửa. Nó không kêu một tiếng. Móng vuốt gõ lách cách dọc hành lang.",
        }),
    ):
        register_stat_test(monster_id + "_test", {
            "type": "strength",
            "difficulty": difficulty,
            "success_result": "monster_defeated",
            "failure_result": "monster_hits",
        })
        register_stat_test(monster_id + "_push_test", {
            "type": "strength",
            "difficulty": 4,
            "success_result": "monster_pushed",
            "failure_result": "monster_hits",
        })
        register_monster(monster_id, dict(
            monster_data,
            test_id=monster_id + "_test",
            push_test_id=monster_id + "_push_test",
        ))
        register_hazard(monster_id, {"type": "monster", "title": monster_data["name"], "monster_id": monster_id})

    # Events resolved with one test: (id, stat, difficulty, data).
    for hazard_id, stat_type, difficulty, hazard_data in (
        ("opening_shifting_shelves", "knowledge", 6, {
            "title": "Kệ sách đổi chỗ",
            "text": "Lối đi giữa hai hàng kệ dài ra. Bạn rẽ trái, rồi rẽ trái, rồi rẽ trái, và lại đứng trước đúng cuốn sách lúc nãy. Gáy sách nào cũng in cùng một cái tên. Phải tìm ra thứ tự của chúng, trước khi các kệ khép lại.",
            "resist_text": "Bạn đếm số kệ thay vì nhìn chúng. Có một kệ thừa. Bạn bước xuyên qua chỗ đáng lẽ nó đứng, và lối ra ở ngay đó.",
            "fail_text": "Các kệ khép lại từ hai phía, chậm như người ta gập một cuốn sách. Khi chúng mở ra, bạn nằm trên sàn, và không nhớ mình đã nằm đó bao lâu.",
        }),
        ("opening_blotted_girl", "willpower", 6, {
            "title": "Khuôn mặt bị xoá",
            "text": "Bỗng nhiên bạn nhìn thấy một nữ sinh ở cuối phòng. Những vệt đen che kín khuôn mặt cô, như có ai đó đã gạch đi gạch lại. Mỗi lần bạn chớp mắt, cô lại gần thêm một bước. Bạn không thấy chân cô bước.",
            "resist_text": "Bạn ép mình không chớp mắt. Cô đứng yên. Nước mắt bạn chảy ra, và khi bạn lau đi, căn phòng trống không.",
            "fail_text": "Bạn chớp mắt. Những vệt đen ở ngay trước mặt bạn, và bạn nhận ra chúng không phải mực. Chúng là chữ. Tất cả đều nói về bạn.",
        }),
        ("opening_hallucination_voice", "willpower", 6, {
            "title": "Giọng của Thanh",
            "text": "Thanh gọi tên bạn, ngay sau gáy. Giọng nó bình thường, hơi cáu, như mọi lần bạn đến muộn.",
            "resist_text": "Bạn không quay lại. Thanh thật sẽ không đứng im lâu như thế.",
            "fail_text": "Bạn quay lại. Không có ai. Nhưng giọng Thanh vẫn nói tiếp, lần này từ bên trong đầu bạn.",
        }),
        ("opening_hallucination_board", "willpower", 6, {
            "title": "Tên trên tường",
            "text": "Trên tường hiện ra những vệt phấn, từng nét một. Tên bạn. Rồi lại tên bạn. Nét chữ giống hệt chữ của bạn.",
            "resist_text": "Bạn nhắm mắt, đếm đến mười. Khi mở mắt, bức tường trống trơn. Trên ngón tay bạn dính phấn.",
            "fail_text": "Bạn không rời mắt được. Đọc mãi, cái tên mất dần ý nghĩa, và bạn không còn chắc nó là của ai.",
        }),
        ("opening_hallucination_bell", "willpower", 6, {
            "title": "Chuông tan học",
            "text": "Chuông tan học reo. Hành lang đầy tiếng cười, tiếng dép, tiếng gọi nhau. Bạn không thấy một ai.",
            "resist_text": "Bạn bám chặt mép tường cho tới khi tiếng ồn rút đi. Có một tiếng cười nán lại lâu hơn những tiếng khác.",
            "fail_text": "Đám đông đi xuyên qua bạn. Mỗi người mang theo một ít. Khi hành lang lặng đi, bạn không nhớ nổi mình đang tìm gì.",
        }),
    ):
        register_stat_test(hazard_id + "_test", {
            "type": stat_type,
            "difficulty": difficulty,
            "success_result": "event_resisted",
            "failure_result": "event_hurts",
        })
        register_hazard(hazard_id, dict(hazard_data, type="test", damage=1, test_id=hazard_id + "_test"))

    # Events that always hurt.
    register_hazard("opening_breath", {
        "type": "direct",
        "title": "Hơi thở sau gáy",
        "text": "Có ai đó thở ngay sau gáy bạn, đều và chậm, đúng theo nhịp thở của bạn. Bạn nín thở. Hơi thở kia thì không. Khi nó dứt, trên cổ tay bạn có năm vết bầm, xếp như dấu ngón tay.",
        "damage": 1,
    })

    # Disturbing books: resisted with Willpower, shown as normal dialogue.
    for hazard_id, difficulty, hazard_data in (
        ("opening_strain_legend", 5, {
            "damage": 1,
            "text": "Khi gập sách, bạn thấy cô gái trong hình minh hoạ đã quay mặt về phía mình. Lúc nãy cô quay lưng.",
            "resist_text": "Bạn đẩy cuốn sách vào sâu trong kệ và không kiểm tra lại.",
            "fail_text": "Bạn nhắm mắt, và cô vẫn ở đó. Gần hơn một chút.",
        }),
        ("opening_strain_diary", 6, {
            "damage": 1,
            "text": "Nét chữ trong nhật ký run dần. Bạn nghe tiếng ai đó khóc, và mất một lúc mới biết nó không phát ra từ trang giấy.",
            "resist_text": "Bạn chạm lên má mình. Khô. Không phải bạn.",
            "fail_text": "Bạn chạm lên má mình. Ướt. Bạn nhớ rất rõ cái ngày đó, dù bạn chưa từng ở đó.",
        }),
        ("opening_strain_guide", 5, {
            "damage": 1,
            "text": "Mỗi lần bạn chớp mắt, những ký hiệu trên giấy lại nhích đi một chút. Chúng đang xếp hàng.",
            "resist_text": "Bạn gập tờ giấy lại trước khi chúng xếp xong.",
            "fail_text": "Chúng xếp xong. Bạn đọc được. Rồi bạn quên ngay mình vừa đọc gì, chỉ còn cảm giác là mình đã đồng ý.",
        }),
    ):
        register_stat_test(hazard_id + "_test", {
            "type": "willpower",
            "difficulty": difficulty,
            "success_result": "mind_held",
            "failure_result": "mind_hurt",
        })
        register_hazard(hazard_id, dict(hazard_data, type="mental", test_id=hazard_id + "_test"))
