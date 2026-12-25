define woman = Character("Người phụ nữ")
define thanh = Character("Thanh")

image thanh = Transform("assets/images/characters/thanh.png", xysize=(440, 660), fit="contain")
image thanh scared = Transform("assets/images/characters/thanh_scared.png", xysize=(440, 660), fit="contain")
image woman = Transform("assets/images/characters/woman.png", xysize=(440, 660), fit="contain")

transform character_right:
    xalign 0.8
    yalign 1.0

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

label opening_prologue:
    scene black
    if persistent.opening_prologue_seen:
        menu:
            "Xem lại đoạn mở đầu":
                pass
            "Bỏ qua":
                jump opening_placeholder

    scene bg opening_prologue
    with dissolve
    "Bạn quen Thanh từ hồi còn bé. Từ hồi đó, nó đã mê những chuyện mà người lớn dặn đừng kể sau khi trời tối."
    show thanh at character_right
    with dissolve
    "Chiều nay nó tìm được một tờ giấy trong thư viện. Không tên sách, không mã số. Nó bảo tờ giấy nằm ngay trang nó mở ra, như thể đang đợi."
    thanh "Ở lại với tao một lát thôi. Làm xong rồi về."
    "Nghe ngu thật. Nhưng bạn chẳng có việc gì để làm, và Thanh thì đã kéo sẵn ghế."
    "Chuông tan học reo. Tiếng dép, tiếng cười, tiếng gọi nhau ngoài hành lang thưa dần. Rồi không còn gì nữa."
    "Thanh trải tờ giấy lên bàn. Một nét mực chạy ngoằn ngoèo từ mép này sang mép kia, không nhấc bút lần nào."
    "Nó đặt một đồng xu vào giữa tờ giấy, rồi kéo ngón tay bạn lên trên. Đồng xu lạnh hơn mức một đồng xu nên lạnh."
    thanh "Giữ yên. Nghĩ gì cũng được, nhưng đừng buông."
    thanh "À, còn chuyện này. Trong giấy ghi là sẽ có thứ thử mày."
    "Nó cười khi nói câu đó. Bạn cũng cười. Trong phòng có ba tiếng cười."

    call screen test_tutorial_screen(Return())

    "Có gì đó kéo đồng xu. Rất nhẹ. Từ phía dưới mặt bàn."
    $ tutorial_stat = get_effective_character_stats("player")["willpower"]
    $ tutorial_difficulty = get_stat_test("opening_prologue_test")["difficulty"]
    menu:
        "Bài test Willpower: bạn có [tutorial_stat] điểm, độ khó là [tutorial_difficulty]."
        "Giữ chặt đồng xu":
            pass

    $ test_result = run_stat_test("opening_prologue_test")
    call show_card_draw(test_result) from _call_opening_show_card_draw_1
    if test_result["automatic_override"]:
        "(Lá bài này quyết định luôn kết quả, không cần so điểm.)"
    elif test_result["success"]:
        "(Tổng điểm bằng hoặc cao hơn độ khó, nên bài test đạt.)"
    else:
        "(Tổng điểm thấp hơn độ khó, nên bài test không đạt. Khi khám phá, bạn thường được thử lại, nhưng mỗi lần thử tốn một lượt.)"

    if test_result["success"]:
        "Bạn giữ được. Dưới ngón tay, đồng xu thôi cựa quậy."
    else:
        "Ngón tay bạn trượt đi. Chỉ một chút thôi. Đồng xu tự xoay một vòng rồi nằm im."
    show thanh scared at character_right
    with dissolve
    "Thanh không nói gì. Khi bạn ngẩng lên, nó đang nhìn vào một điểm ngay sau vai bạn."
    thanh "Đừng quay lại."
    scene black
    "Đèn tắt."
    $ persistent.opening_prologue_seen = True
    jump opening_placeholder

label opening_placeholder:
    $ migrate_opening_starting_inventory()
    $ enter_location("opening_location")

    scene black
    "Một tiếng chuông. Rồi im bặt, như có ai bịt miệng nó lại."
    $ show_location_background("opening_location")
    with dissolve
    "Bạn ngẩng đầu khỏi mặt bàn. Bạn không nhớ mình đã gục xuống. Ngoài cửa sổ, hoàng hôn đỏ đến mức không còn giống ánh sáng nữa."
    "Tờ giấy biến mất. Đồng xu nằm trong túi bạn, dù bạn không nhớ đã cất nó."
    "Chiếc ghế đối diện vẫn còn ấm. Thanh không có ở đó."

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

# Counts trips. The map can be used while a room description is still open; the visit that
# was interrupted compares this number and stops, instead of going on in the wrong room.
default location_visit = 0

label enter_location_flow(location_id):
    $ renpy.dynamic("visit_number")
    $ visit_number = location_visit
    if not enter_location(location_id):
        return
    if show_location_background(location_id):
        with dissolve
    call show_location_intro(location_id) from _call_show_location_intro
    if location_visit != visit_number:
        return
    if current_scenario_id == "opening" and location_id == "opening_gate":
        if not is_opening_ritual_completed():
            call opening_gate_barrier from _call_opening_gate_barrier
    return

label travel_to_location(location_id):
    # Moving costs one round. An event that falls due happens in the new location.
    if not enter_location(location_id):
        return
    $ renpy.dynamic("trip_number")
    $ location_visit += 1
    $ trip_number = location_visit
    $ begin_hazard_timer()
    $ advance_round("travel:%s:%d" % (location_id, time_state["round_index"]))
    if is_dead():
        return
    if show_location_background(location_id):
        with dissolve
    # A monster in the room comes first: nothing else can be done until it is dealt with.
    $ met_monster = get_waiting_monster() is not None
    call run_waiting_monsters from _call_travel_run_waiting_monsters
    if is_dead():
        return
    if flee_destination is None:
        call enter_location_flow(location_id) from _call_travel_enter_location_flow
        if location_visit != trip_number:
            return
        if not met_monster and is_hazard_due():
            call run_random_hazard from _call_travel_run_random_hazard
    call finish_fleeing from _call_travel_finish_fleeing
    return

label finish_fleeing:
    if flee_destination is not None and not is_dead():
        $ next_location_id = flee_destination
        $ flee_destination = None
        call travel_to_location(next_location_id) from _call_flee_travel_to_location
    return

label opening_idle:
    pause
    jump opening_idle

label opening_action_examine_desk:
    "Bụi phủ kín mặt bàn, dày như đã nhiều năm. Chỉ có một khoảng hình chữ nhật là sạch, đúng chỗ tờ giấy từng nằm."
    "Cạnh đó có dấu tay hằn trong bụi. Bạn ướm thử. Vừa khít tay bạn."
    return True

label opening_action_remember_opening:
    $ test_result = run_stat_test("opening_remember_opening_test")
    if not test_result["valid"]:
        "Bạn cố nhớ. Có gì đó trong đầu bạn đẩy ngược trở lại."
        return False
    call show_card_draw(test_result) from _call_opening_show_card_draw_2
    if test_result["outcome"] == "opening_memory_recovered":
        "Đèn tắt. Đồng xu vẫn nằm giữa tờ giấy. Trong bóng tối, bạn nghe Thanh thở, rồi nghe thêm một hơi thở nữa."
        "Tờ giấy tự nhấc mình khỏi mặt bàn. Một luồng gió xé nó làm ba, chậm rãi, như người ta xé một lá thư. Mỗi mảnh bay về một hướng trong trường."
        "Bạn mở mắt. Tay bạn đang nắm chặt đồng xu đến hằn đỏ."
        $ mark_permanent_progress("memories", "ritual_invitation")
        $ collect_clue("ritual_memory")
    else:
        "Tiếng giấy sột soạt. Giọng Thanh đang nói gì đó, rất gần. Bạn nghe rõ từng chữ, nhưng không hiểu chữ nào."
        "Rồi ký ức khép lại, như một cánh cửa có người giữ ở phía bên kia."
        return False
    return True

label opening_action_search_personal_items:
    "Khăn tay. Đồng xu. Không có mảnh giấy nào."
    "Bạn đếm lại lần nữa cho chắc. Trong ngăn bàn có thêm một sợi tóc dài. Không phải của bạn."
    return True

label opening_action_read_guard_log:
    "Những trang đầu của sổ trực rất bình thường: giờ tan học, số phòng đã khoá. Càng về cuối, nét chữ càng ấn mạnh, có chỗ rách cả giấy."
    "'Lại thấy nữ sinh ở hành lang phía đông sau khi trời tối. Không tìm được ai khi tới nơi.' Câu này lặp lại ở bảy trang liên tiếp."
    "Trang cuối là một nét chữ khác: 'Học sinh còn ở lại nên về trước hoàng hôn.' Ngoài cửa sổ, hoàng hôn vẫn chưa chịu tắt."
    $ collect_clue("guard_log_sighting")
    $ mark_permanent_progress("lore", "guard_log_read")
    return True

label opening_action_examine_nurse:
    "Bạn dừng lại cách chiếc giường vài bước. Nữ y tá nằm đó, mắt mở, như đang chờ bạn nói xong một câu."
    "Quanh người bà là những trang giấy rách. Nét mực trên một trang giống hệt hình khắc trên đồng xu."
    "Sàn nhà có vết kéo lê và những nét vẽ bỏ dở quanh chân giường. Vết kéo hướng về phía cửa. Hướng bạn vừa bước vào."
    $ collect_clue("failed_nurse_ritual")
    $ mark_permanent_progress("lore", "failed_nurse_ritual")
    return True

label opening_action_read_nurse_records:
    "Phiếu khám, sổ thuốc, lịch trực. Những thứ của một người từng nghĩ rằng ngày mai mình vẫn đi làm."
    "Giữa hai tập hồ sơ kẹp một tờ giấy rời, vẽ lại ký hiệu trên đồng xu. Bên dưới là một câu, được đồ đi đồ lại nhiều lần: 'Đặt vật đánh dấu ở điểm kết thúc.'"
    "Hai chữ 'kết thúc' được gạch chân đến rách giấy."
    $ mark_permanent_progress("documents", "nurse_records")
    $ collect_clue("nurse_records")
    return True

label opening_action_read_urban_legend:
    "Cuốn sách mỏng, giấy phồng lên vì ẩm. Trang nói về ngôi trường này bị lật nhiều đến mức mềm như vải."
    "Người ta kể về một nữ sinh xuất hiện lúc chiều muộn và tấn công những ai còn ở lại. Người thì bảo cô tóc dài, người thì bảo tóc ngắn. Không ai tả được khuôn mặt."
    "Chỉ là lời đồn. Bạn tự nhủ như vậy, và nhận ra mình vừa nói thành tiếng."
    $ collect_clue("student_urban_legend")
    call run_hazard("opening_strain_legend") from _call_opening_strain_legend
    return True

label opening_action_read_student_diary:
    "Cuốn nhật ký tự mở ra ở trang bị gập. Người viết kể về một nữ sinh bị cả lớp làm ngơ, rồi bị làm nhục. Kể rất kỹ, kỹ như người đã đứng nhìn."
    "'Hôm nay bạn ấy không khóc nữa.' Sau dòng đó là một buổi chiều, rồi cô gái không bao giờ quay lại trường."
    "Chỗ đáng lẽ ghi tên cô đã bị cào nát. Ngày tháng trùng với thời điểm những lời đồn bắt đầu."
    $ collect_clue("school_bullying_record")
    $ mark_permanent_progress("lore", "school_bullying_record")
    call run_hazard("opening_strain_diary") from _call_opening_strain_diary
    return True

label opening_action_read_ritual_guide:
    "Tờ hướng dẫn kẹp trong một quyển sách cũ. Hình vẽ rất đơn giản: một tờ giấy, một nét mực dài, một đồng xu. Bạn nhận ra tờ giấy ngay. Giấy ngả vàng, mép hơi cháy."
    "Các bước dừng lại ở chỗ đặt đồng xu. Phần sau đã bị xé, gọn gàng, bởi một người không muốn ai đọc tiếp."
    "Bên lề có một dòng viết tay: 'Đã bắt đầu thì đừng bỏ dở.'"
    $ collect_clue("ritual_instruction")
    $ mark_permanent_progress("lore", "ritual_guide")
    call run_hazard("opening_strain_guide") from _call_opening_strain_guide
    return True

label opening_action_find_fragment_2:
    if has_permanent_progress("documents", "fragment_library"):
        "Tay bạn tự tìm đến đúng gáy sách đó. Bạn chưa từng đứng ở đây. Bạn đã đứng ở đây rồi. Mảnh giấy vẫn nằm chờ."
        $ add_item("ritual_fragment_library")
        return True

    $ test_result = run_stat_test("opening_fragment_2_test")
    if not test_result["valid"]:
        "Những gáy sách nhoè đi mỗi khi bạn cố đọc chúng."
        return False
    call show_card_draw(test_result) from _call_opening_show_card_draw_3
    if test_result["outcome"] == "fragment_2_found":
        "Có một cuốn bị đẩy sâu hơn những cuốn khác. Chỉ vài milimét. Như có ai đó giấu vội, rồi mong bạn sẽ thấy."
        "Bạn rút nó ra. Một mảnh giấy trượt theo, ấm như vừa rời khỏi tay người."
        $ add_item("ritual_fragment_library")
        $ mark_permanent_progress("documents", "fragment_library")
        return True
    else:
        "Bạn dò từng gáy sách. Đến cuối kệ, bạn quay lại đếm, và số sách đã khác. Không có mảnh giấy nào."
        return False

label opening_action_break_fragment_3:
    if has_permanent_progress("documents", "fragment_classroom_a"):
        "Bạn biết trước tiếng gỗ gãy sẽ vang lên thế nào. Nó vang lên đúng như thế. Mảnh giấy nằm dưới đáy tủ."
        $ add_item("ritual_fragment_classroom_a")
        return True

    $ test_result = run_stat_test("opening_fragment_3_test")
    if not test_result["valid"]:
        "Bạn vừa chạm vào mép tủ thì cổ tay nhói lên, và bạn buông ra."
        return False
    call show_card_draw(test_result) from _call_opening_show_card_draw_4
    if test_result["outcome"] == "fragment_3_found":
        "Bạn dồn hết sức bẩy cánh gỗ khỏi khung. Chốt bật ra với một tiếng rắc, khô như tiếng xương."
        "Dưới đáy tủ là một mảnh giấy. Mặt trong cánh tủ đầy vết cào. Từ bên trong."
        $ add_item("ritual_fragment_classroom_a")
        $ mark_permanent_progress("documents", "fragment_classroom_a")
        return True
    else:
        "Cánh tủ rung bần bật nhưng không chịu mở. Có lẽ phải có thứ gì đó để bẩy. Khi bạn dừng tay, nó vẫn rung thêm một lúc."
        return False

label opening_action_recover_fragment_1:
    if has_permanent_progress("memories", "fragment_classroom_b"):
        "Bạn đi thẳng tới góc khuất sau bảng, không cần nghĩ. Mảnh giấy ở đó, như mọi lần."
        $ add_item("ritual_fragment_classroom_b")
        return True

    $ test_result = run_stat_test("opening_fragment_1_test")
    if not test_result["valid"]:
        "Bạn nhắm mắt. Chỉ có tiếng chuông, rất xa, và cái lạnh trong túi áo."
        return False
    call show_card_draw(test_result) from _call_opening_show_card_draw_5
    if test_result["outcome"] == "fragment_1_found":
        "Bạn nhắm mắt và để luồng gió đó thổi qua lần nữa. Nó đi dọc hành lang, rẽ vào đây, rồi dừng lại sau tấm bảng."
        "Bạn mở mắt. Mảnh giấy mắc dưới chân bàn trong góc tối. Bạn nhặt nó lên thật nhanh, và không nhìn vào phần tối còn lại."
        $ add_item("ritual_fragment_classroom_b")
        $ mark_permanent_progress("memories", "fragment_classroom_b")
        return True
    else:
        "Bạn lần theo tiếng giấy sột soạt trong đầu. Nó dừng lại ngay khi bạn bắt đầu lắng nghe."
        return False

label opening_action_complete_ritual:
    if not can_complete_opening_ritual():
        "Vẫn còn thiếu. Tờ giấy biết điều đó, và bạn cũng vậy."
        return False

    "Bạn đặt ba mảnh giấy lên bàn. Chúng tự nhích lại gần nhau, mép khớp vào mép, như một vết thương khép miệng."
    "Một nét mực liền mạch chạy qua cả ba mảnh. Bạn cầm đồng xu lên. Phải đặt nó ở đâu?"
    menu:
        "Giữa tờ giấy":
            $ opening_coin_correct = False
        "Điểm bắt đầu của nét mực":
            $ opening_coin_correct = False
        "Điểm kết thúc của nét mực":
            $ opening_coin_correct = True

    if not opening_coin_correct:
        "Đồng xu vừa chạm giấy, có ai đó thở ra ngay trên mặt bàn. Ba mảnh giấy bung ra, đồng xu lăn xuống sàn, lăn mãi không chịu đổ."
        "Bạn mất một lúc mới gom lại được tất cả. Không phải chỗ đó. Lần trước cũng không phải."
        # The action itself costs one round; a wrong guess costs one more.
        $ advance_round("opening_wrong_coin:%d" % time_state.get("round_index", 0))
        return False

    "Đồng xu nằm xuống điểm cuối của nét mực. Không có gì xảy ra. Rồi bạn nhận ra mình nghe được tiếng gió, tiếng lá, những thứ đã biến mất từ lúc bạn tỉnh dậy."
    "Màu đỏ ngoài cửa sổ nhạt đi. Ở cuối sân, thứ gì đó chắn trước cổng tan ra như sương."
    "Nghi thức đã kết thúc. Bạn nên đi ngay, trước khi có thứ gì đổi ý."
    $ mark_opening_ritual_completed()
    return True

label opening_gate_barrier:
    $ opening_state = get_opening_temporary_state()
    if opening_state.get("barrier_seen", False):
        "Màn chắn vẫn ở đó. Lần này nó ấm hơn, và có dấu tay in từ phía bên kia."
        return
    $ opening_state["barrier_seen"] = True
    "Cổng ở ngay trước mặt. Còn vài bước nữa thì tay bạn chạm phải một thứ lạnh và cứng, dù trước mắt không có gì."
    "Bạn đẩy. Không khí gợn lên quanh bàn tay rồi lặng xuống, như mặt nước vừa nuốt một hòn sỏi. Ở phía bên kia, có thứ gì đó đẩy lại, nhẹ đúng bằng bạn."
    "Đồng xu trong túi buốt lên. Có việc vẫn còn dang dở, và nơi này sẽ không cho bạn về khi chưa xong."
    return

label opening_action_escape_school:
    if not is_opening_ritual_completed():
        "Chưa được. Nơi này vẫn chưa xong với bạn."
        return False
    call opening_ending from _call_opening_ending
    return True

label opening_ending:
    hide screen gameplay_hud
    hide screen location_screen
    hide screen action_menu
    hide screen location_intro_screen
    scene black
    "Bạn chạy. Sân trường dài hơn bạn nhớ. Sau lưng, từng ô cửa sổ tắt màu đỏ, lần lượt, như có người đi dọc hành lang tắt đèn."
    scene bg opening_ending
    with dissolve
    "Rồi bạn đã ở ngoài cổng. Trời tối bình thường. Có tiếng xe chạy đâu đó."
    show woman at character_right
    with dissolve
    "Một người phụ nữ đứng chờ sẵn. Cô ấy không nhìn mặt bạn. Cô ấy nhìn tờ giấy trong tay bạn."
    woman "Tôi thuộc Cục Quản lý Hiện tượng Siêu nhiên. Có vẻ cậu vừa trải qua một chuyện không dễ giải thích."
    "Bạn muốn hỏi về Thanh. Nhưng khi mở miệng, bạn phải mất một lúc mới nhớ ra cái tên đó."
    "Sau lưng bạn, trong ngôi trường tối om, chuông tan học reo lên một lần nữa."
    call screen scenario_ending(
        "The Last Bell — Kết thúc: Thoát khỏi vòng lặp",
        "Bạn đã ra khỏi trường. Một mình.",
    )
    scene black
    jump end_selected_scenario
