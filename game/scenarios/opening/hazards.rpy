init 0 python:
    # Monsters: fought with Strength.
    for monster_id, difficulty, monster_data in (
        ("opening_shadow_student", 4, {
            "name": "Bóng học sinh",
            "description": "Một cái bóng mặc đồng phục, không có mặt.",
            "damage": 1,
            "appear_text": "Một cái bóng tách khỏi góc tường. Nó mặc đồng phục như bạn, đứng như bạn, nghiêng đầu cùng lúc với bạn. Chỗ đáng lẽ là khuôn mặt chỉ có một khoảng tối.",
            "hit_text": "Nó ở ngay trước mặt bạn trước khi bạn kịp chớp mắt. Cạnh bàn đập vào sườn bạn.",
            "defeat_text": "Cái bóng vỡ ra như khói. Trong một thoáng, bạn thấy khuôn mặt nó. Bạn ước gì mình không thấy.",
            "flee_text": "Bạn chạy ra hành lang và nấp lại. Tiếng bước chân đi ngang qua, dừng một lúc, rồi đi tiếp. Nhịp bước giống hệt của bạn.",
        }),
        ("opening_chalk_figure", 5, {
            "name": "Hình nhân bụi phấn",
            "description": "Bụi phấn kết lại thành hình người.",
            "damage": 1,
            "appear_text": "Bụi phấn trên sàn cuộn lên, đứng thẳng dậy, có vai, có tay. Mỗi bước đi, nó rơi lả tả từng mảng trắng. Dưới lớp phấn có thứ gì đó màu hồng.",
            "hit_text": "Cánh tay phấn cứng như đá giáng xuống vai bạn. Bạn nếm thấy vị phấn trong miệng.",
            "defeat_text": "Nó nứt làm đôi rồi đổ sụp thành một đống bụi. Đống bụi vẫn phập phồng thêm vài nhịp.",
            "flee_text": "Bạn đóng sập cửa sau lưng. Tiếng phấn cào lên gỗ kéo dài một lúc. Nó đang viết gì đó.",
        }),
        ("opening_locker_crawler", 6, {
            "name": "Thứ trong tủ",
            "description": "Một thứ có quá nhiều khớp tay.",
            "damage": 1,
            "appear_text": "Một cánh tủ hé mở. Một bàn tay thò ra, rồi một khuỷu tay, rồi thêm một khuỷu tay nữa. Thứ đó bò xuống sàn, xoay từng khớp một, cho tới khi quay về phía bạn.",
            "hit_text": "Nó siết lấy cổ chân bạn và kéo. Đầu bạn đập xuống sàn. Bàn tay nó mềm và ấm.",
            "defeat_text": "Nó co rúm lại, gập từng khớp một rồi rút vào tủ. Cánh tủ khép lại. Bên trong có tiếng khóc rất nhỏ.",
            "flee_text": "Bạn giật chân ra và chạy. Sau lưng, cánh tủ khép lại rất khẽ, như không muốn làm phiền ai.",
        }),
    ):
        register_stat_test(monster_id + "_test", {
            "type": "strength",
            "difficulty": difficulty,
            "success_result": "monster_defeated",
            "failure_result": "monster_hits",
        })
        register_monster(monster_id, dict(monster_data, test_id=monster_id + "_test"))
        register_hazard(monster_id, {"type": "monster", "monster_id": monster_id})

    # Hallucinations and disturbing books: resisted with Willpower.
    for hazard_id, difficulty, hazard_data in (
        ("opening_hallucination_voice", 6, {
            "damage": 1,
            "text": "Thanh gọi tên bạn, ngay sau gáy. Giọng nó bình thường, hơi cáu, như mọi lần bạn đến muộn.",
            "resist_text": "Bạn không quay lại. Thanh thật sẽ không đứng im lâu như thế.",
            "fail_text": "Bạn quay lại. Không có ai. Nhưng giọng Thanh vẫn nói tiếp, lần này từ bên trong đầu bạn.",
        }),
        ("opening_hallucination_board", 6, {
            "damage": 1,
            "text": "Trên tường hiện ra những vệt phấn, từng nét một. Tên bạn. Rồi lại tên bạn. Nét chữ giống hệt chữ của bạn.",
            "resist_text": "Bạn nhắm mắt, đếm đến mười. Khi mở mắt, bức tường trống trơn. Trên ngón tay bạn dính phấn.",
            "fail_text": "Bạn không rời mắt được. Đọc mãi, cái tên mất dần ý nghĩa, và bạn không còn chắc nó là của ai.",
        }),
        ("opening_hallucination_bell", 6, {
            "damage": 1,
            "text": "Chuông tan học reo. Hành lang đầy tiếng cười, tiếng dép, tiếng gọi nhau. Bạn không thấy một ai.",
            "resist_text": "Bạn bám chặt mép tường cho tới khi tiếng ồn rút đi. Có một tiếng cười nán lại lâu hơn những tiếng khác.",
            "fail_text": "Đám đông đi xuyên qua bạn. Mỗi người mang theo một ít. Khi hành lang lặng đi, bạn không nhớ nổi mình đang tìm gì.",
        }),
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
