define woman = Character("Người phụ nữ")

init -10 python:
    OPENING_RITUAL_FRAGMENT_IDS = (
        "ritual_fragment_classroom_b",
        "ritual_fragment_library",
        "ritual_fragment_classroom_a",
    )

    def get_opening_temporary_state():
        if current_scenario_id != "opening":
            return None
        scenario_state = ensure_scenario_state("opening")
        return scenario_state["temporary"]

    def is_opening_ritual_completed():
        state = get_opening_temporary_state()
        return bool(state and state.get("opening_ritual_completed", False))

    def mark_opening_ritual_completed():
        state = get_opening_temporary_state()
        if state is None:
            return False
        state["opening_ritual_completed"] = True
        return True

    def migrate_opening_starting_inventory():
        if current_scenario_id != "opening":
            return False
        if not has_item("handkerchief"):
            if not add_item("handkerchief"):
                return False
        if not has_item("ritual_coin"):
            if not add_item("ritual_coin"):
                return False
        legacy_item_ids = {
            "ritual_fragment_1",
            "ritual_fragment_2",
            "ritual_fragment_3",
            "ritual_fragment_4",
            "spirit_tonic",
            "bloody_crucifix",
            "pen",
        }
        profile = get_character_profile("player")
        if profile is not None:
            profile["items"] = [
                entry for entry in profile["items"]
                if entry.get("id") not in legacy_item_ids
            ]

        initial_state = scenario_initial_states.get("opening")
        if initial_state is not None:
            initial_state["initial_inventory"] = [
                entry for entry in initial_state.get("initial_inventory", [])
                if entry.get("id") not in legacy_item_ids
            ]
            initial_state.pop("initial_spirit", None)
            initial_state.pop("initial_max_spirit", None)
        return True

    def migrate_opening_starting_inventory_after_load():
        if current_scenario_id == "opening":
            migrate_opening_starting_inventory()

    def get_opening_ritual_fragment_count():
        return sum(1 for item_id in OPENING_RITUAL_FRAGMENT_IDS if has_item(item_id))

    def can_complete_opening_ritual():
        return (
            get_opening_ritual_fragment_count() == len(OPENING_RITUAL_FRAGMENT_IDS)
            and has_item("ritual_coin")
        )

    config.after_load_callbacks.append(migrate_opening_starting_inventory_after_load)

label opening_placeholder:
    $ migrate_opening_starting_inventory()
    $ enter_location("opening_location")

    scene black
    "Một tiếng chuông xa vọng đến rồi tắt đột ngột."
    "Bạn mở mắt giữa những dãy bàn học trống trải. Ánh hoàng hôn đỏ sẫm hắt qua cửa sổ; chiếc đồng hồ trên tường đã ngừng chạy."
    "Trong túi có một đồng xu lạnh ngắt. Mặt bàn trước mắt trống không, dù bạn có cảm giác ở đó vừa có một thứ gì."

    show screen gameplay_hud
    call enter_location_flow("opening_location") from _call_enter_location_flow
    jump opening_idle

label show_location_intro(location_id):
    $ location_data = get_location(location_id)
    if location_data:
        $ location_intro = location_data.get("intro", location_data["description"])
        $ location_intro_pages = paginate_dialogue_text(location_intro)
        $ location_intro_page = 0
        call screen location_intro_screen(
            location_data["name"],
            location_intro_pages,
            dismiss_on_continue=True,
        )
    return

label enter_location_flow(location_id):
    if not enter_location(location_id):
        return
    call show_location_intro(location_id) from _call_show_location_intro
    if current_scenario_id == "opening" and location_id == "opening_gate":
        if not is_opening_ritual_completed():
            call opening_gate_death from _call_opening_gate_death
    return

label opening_idle:
    pause
    jump opening_idle

label opening_action_examine_desk:
    "Bạn kéo ghế sát bàn. Mặt gỗ phủ bụi, chỉ còn một khoảng sạch hình chữ nhật như thể một tờ giấy vừa được nhấc khỏi đó."
    "Không còn mảnh giấy nào trên bàn. Đồng xu trong túi lạnh buốt khi bạn chạm tay vào."
    return True

label opening_action_remember_opening:
    $ test_result = run_stat_test("opening_remember_opening_test")
    if not test_result["valid"]:
        "Bạn cố lần theo ký ức, nhưng đầu óc đau nhói trước khi một hình ảnh hiện ra."
        return False
    "[describe_stat_test_result(test_result)]"
    if test_result["outcome"] == "opening_memory_recovered":
        "Ký ức trở lại thành một mảnh ngắn: đồng xu từng được đặt giữa một tờ giấy trên chiếc bàn này."
        "Tờ giấy biến mất. Một luồng gió quật qua căn phòng, xé nó thành ba mảnh rồi cuốn mỗi mảnh về một hướng khác nhau trong trường."
        "Bạn mở mắt. Đồng xu vẫn còn trong túi, nhưng tờ giấy không còn ở đây."
        $ mark_permanent_progress("memories", "ritual_invitation")
    else:
        "Bạn nghe tiếng giấy sột soạt và một giọng nói quen thuộc, nhưng gương mặt vẫn khuất sau màn sương."
        "Ký ức không chịu trở lại trọn vẹn."
        return False
    return True

label opening_action_search_personal_items:
    "Bạn kiểm tra túi áo và ngăn bàn. Chiếc khăn tay và đồng xu vẫn còn đó; không có mảnh giấy nào."
    return True

label opening_action_strength_training:
    $ test_result = run_stat_test("opening_strength_training_test")
    if not test_result["valid"]:
        "Bạn thử nhấc vật nặng, nhưng cơn đau ở vai buộc bạn phải dừng lại."
        return False
    "[describe_stat_test_result(test_result)]"
    if test_result["outcome"] == "strength_training_passed":
        "Bạn chống chân xuống sàn, dồn sức nâng chiếc hộp dụng cụ khỏi lối đi. Cơ vai căng cứng, nhưng lần này vật nặng nhích lên."
        "Sau vài nhịp thở, bạn đặt nó xuống. Cánh tay vẫn run nhẹ; giờ bạn biết mình có thể dùng sức để phá chiếc hộc tủ mắc kẹt."
        $ increase_stat("strength", 1)
        return True
    else:
        "Bạn ghì tay vào chiếc hộp và thử nâng. Nó chỉ rung lên một chút rồi nằm im; tiếng kim loại va vào sàn vang khô khốc."
        return False

label opening_action_read_guard_log:
    "Bạn phủi lớp bụi trên cuốn sổ trực rồi mở đến những trang gần cuối. Nhiều dòng ghi giờ tan học, số phòng đã khóa và những lần bảo vệ phải quay lại vì nghe tiếng động."
    "Một dòng được viết đậm hơn những dòng khác: 'Lại thấy nữ sinh ở hành lang phía đông sau khi trời tối. Không tìm được ai khi tới nơi.'"
    "Bên dưới, nét chữ đổi khác: 'Học sinh còn ở lại nên về trước hoàng hôn.' Không có tên người viết hay lời giải thích."
    $ collect_clue("student_urban_legend")
    $ mark_permanent_progress("lore", "guard_log_read")
    return True

label opening_action_examine_nurse:
    "Bạn dừng lại cách chiếc giường một khoảng. Nữ y tá nằm bất động bên cạnh những trang giấy rách; nét mực trên một trang trùng với hình dạng bạn thấy trên đồng xu."
    "Không có lời giải thích nào ở đây. Chỉ có vài vết kéo lê trên sàn và những dấu vẽ đứt quãng quanh chân giường."
    $ collect_clue("failed_nurse_ritual")
    $ mark_permanent_progress("lore", "failed_nurse_ritual")
    return True

label opening_action_read_nurse_records:
    "Trong tủ hồ sơ, bạn tìm được những phiếu khám và ghi chép công việc của nữ y tá. Phần lớn là thông tin thường ngày, không có gì bất thường."
    "Một tờ giấy rời bị kẹp giữa hai hồ sơ. Trên đó có sơ đồ cùng ký hiệu giống trên đồng xu và câu ghi chú ngắn: 'Đặt vật đánh dấu ở điểm kết thúc.'"
    "Tài liệu không nói ai đã viết câu này, cũng không giải thích người viết định làm gì."
    $ mark_permanent_progress("documents", "nurse_records")
    $ mark_permanent_progress("lore", "nurse_records")
    return True

label opening_action_read_urban_legend:
    "Bạn kéo cuốn sách mỏng khỏi kệ. Trang giấy sần lên vì ẩm, còn tiêu đề về truyền thuyết trong trường đã phai gần hết."
    "Đoạn ghi chép kể rằng một nữ sinh thường xuất hiện vào buổi chiều muộn, khi khuôn viên đã vắng. Người ta nói cô tấn công những ai vẫn còn ở lại, nhưng các lời kể không thống nhất về diện mạo."
    "Bạn khép sách lại. Đây là lời đồn, không phải lời giải thích."
    $ collect_clue("student_urban_legend")
    return True

label opening_action_read_student_diary:
    "Bạn mở cuốn nhật ký ở trang được gập lại. Người viết kể về một nữ sinh thường bị cô lập và làm nhục trong lớp."
    "Những dòng cuối đứt quãng, chỉ nhắc rằng sau một buổi chiều, cô gái ấy không quay lại trường. Không có cái tên nào được ghi đầy đủ."
    "Ngày tháng trên trang giấy gần với thời điểm xuất hiện trong những lời đồn về nữ sinh ma."
    $ collect_clue("school_bullying_record")
    $ mark_permanent_progress("lore", "school_bullying_record")
    return True

label opening_action_read_ritual_guide:
    "Tờ hướng dẫn được kẹp trong một quyển sách cũ. Nó trình bày trò triệu hồi theo từng bước, với hình vẽ một tờ giấy duy nhất và một đồng xu."
    "Phần hướng dẫn kết thúc ở bước đặt đồng xu. Mép giấy bị rách, nên bạn không biết điều gì xảy ra sau đó."
    "Một dòng ghi chú ở lề nhắc người đọc không được bỏ dở trình tự."
    $ collect_clue("ritual_instruction")
    $ mark_permanent_progress("lore", "ritual_guide")
    return True

label opening_action_find_fragment_2:
    if has_permanent_progress("documents", "fragment_library"):
        "Bạn nhớ vị trí đã phát hiện ở vòng trước. Sau vài phút rà lại gáy sách, mảnh giấy lộ ra giữa hai tập tài liệu."
        $ add_item("ritual_fragment_library")
        return True

    $ test_result = run_stat_test("opening_fragment_2_test")
    if not test_result["valid"]:
        "Bạn cố phân tích cách sắp xếp tài liệu nhưng không thể tập trung đủ lâu."
        return False
    "[describe_stat_test_result(test_result)]"
    if test_result["outcome"] == "fragment_2_found":
        "Bạn so sánh khoảng trống giữa các quyển sách với độ dày của những tập hồ sơ kế bên. Một cuốn bị đẩy sâu hơn hẳn, để lộ mép giấy mắc phía sau."
        "Bạn rút nhẹ cuốn sách, rồi lấy một mảnh giấy mắc giữa hai ngăn."
        $ add_item("ritual_fragment_library")
        $ mark_permanent_progress("documents", "fragment_library")
        return True
    else:
        "Bạn rà từng gáy sách và thử đối chiếu khoảng trống trên kệ. Có vài chỗ xếp lệch, nhưng không có mảnh giấy nào."
        return False

label opening_action_break_fragment_3:
    if has_permanent_progress("documents", "fragment_classroom_a"):
        "Bạn nhớ chiếc hộc tủ đã bật ra ở vòng trước. Dưới lớp gỗ vỡ vẫn còn một mảnh giấy."
        $ add_item("ritual_fragment_classroom_a")
        return True

    $ test_result = run_stat_test("opening_fragment_3_test")
    if not test_result["valid"]:
        "Bạn nắm lấy mép hộc tủ nhưng phải buông tay khi cơn đau nhói lên ở cổ tay."
        return False
    "[describe_stat_test_result(test_result)]"
    if test_result["outcome"] == "fragment_3_found":
        "Bạn luồn tay vào khe tủ rồi dùng sức bẩy cánh gỗ cong khỏi khung. Chốt bật ra với một tiếng rắc."
        "Một mảnh giấy mắc dưới đáy tủ. Bạn kéo nó ra và phủi lớp bụi bám trên mép."
        $ add_item("ritual_fragment_classroom_a")
        $ mark_permanent_progress("documents", "fragment_classroom_a")
        return True
    else:
        "Cánh tủ rung bần bật. Một tiếng va đanh vang khắp lớp, nhưng chốt vẫn giữ nguyên; bạn không muốn tiếp tục gây tiếng động."
        return False

label opening_action_recover_fragment_1:
    if has_permanent_progress("memories", "fragment_classroom_b"):
        "Bạn nhớ mảnh giấy bị cuốn tới góc khuất sau bảng. Lần này, bạn tìm thẳng tới đó và nhặt mảnh đầu tiên."
        $ add_item("ritual_fragment_classroom_b")
        return True

    $ test_result = run_stat_test("opening_fragment_1_test")
    if not test_result["valid"]:
        "Bạn cố tập trung vào ký ức, nhưng chỉ nghe thấy tiếng chuông xa và cảm giác lạnh buốt."
        return False
    "[describe_stat_test_result(test_result)]"
    if test_result["outcome"] == "fragment_1_found":
        "Bạn nhắm mắt, lần theo luồng gió trong ký ức. Một mảnh giấy đã bị cuốn vào góc khuất phía sau bảng."
        "Bạn mở mắt, đi tới góc phòng và tìm thấy mảnh giấy mắc dưới chân bàn."
        $ add_item("ritual_fragment_classroom_b")
        $ mark_permanent_progress("memories", "fragment_classroom_b")
        return True
    else:
        "Bạn cố hình dung hướng gió, nhưng tiếng giấy sột soạt tắt mất trước khi bạn tìm ra vị trí."
        return False

label opening_action_complete_ritual:
    if not can_complete_opening_ritual():
        "Bạn vẫn chưa tìm đủ ba mảnh giấy và đồng xu để hoàn thành nghi thức."
        return False

    "Bạn đặt ba mảnh giấy lên bàn. Các mép rách khớp với nhau, tạo thành tờ giấy từng nằm ở đây."
    "Bạn đặt đồng xu vào đúng vị trí đã nhớ. Ánh đỏ ngoài cửa sổ dịu xuống; cánh cổng trường hiện ra rõ ràng ở cuối sân."
    "Nghi thức đã hoàn thành. Lần này, bạn có thể chạy tới cổng."
    $ mark_opening_ritual_completed()
    return True

label opening_gate_death:
    scene black
    "Bạn lao về phía cổng khi nghi thức vẫn còn dang dở."
    "Một bóng nữ sinh đứng chắn lối. Tiếng chuông cuối cùng vang lên khi cô vươn tay về phía bạn."
    "Bóng tối nuốt trọn sân trường. Bạn không kịp thoát."
    $ trigger_death("gate_before_ritual")
    return

label opening_action_escape_school:
    if not is_opening_ritual_completed():
        "Nghi thức chưa hoàn tất. Bạn chưa thể chạy qua cổng."
        return False
    call opening_ending from _call_opening_ending
    return True

label opening_ending:
    hide screen gameplay_hud
    hide screen location_screen
    hide screen action_menu
    hide screen location_intro_screen
    scene black
    "Bạn chạy qua sân trường. Ánh đỏ trên những ô cửa nhạt dần, để lộ màu trời bình thường phía sau."
    "Cánh cổng mở ra. Bên ngoài, một người phụ nữ đứng đợi, ánh mắt dừng lại trên tờ giấy trong tay bạn."
    woman "Tôi thuộc Cục Quản lý Hiện tượng Siêu nhiên. Có vẻ cậu vừa trải qua một chuyện không dễ giải thích."
    "Bạn chưa biết tổ chức ấy là gì, cũng chưa hiểu hết những gì đã xảy ra trong trường."
    "Nhưng lần này, bạn đã bước ra ngoài."
    call screen scenario_ending(
        "The Last Bell — Kết thúc: Thoát khỏi vòng lặp",
        "Nghi thức đã hoàn thành. Bạn đã rời khỏi ngôi trường.",
    )
    jump end_selected_scenario
