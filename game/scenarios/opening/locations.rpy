init 0 python:
    for background_name in (
        "opening_classroom",
        "opening_guard_room",
        "opening_infirmary",
        "opening_library",
        "opening_classroom_a",
        "opening_classroom_b",
        "opening_school_gate",
        "opening_prologue",
        "opening_ending",
    ):
        register_background(background_name, background_name + "_bg.png")

    register_location("opening_location", {
        "name": "Phòng học ban đầu",
        "description": "Lớp học nơi mọi chuyện bắt đầu. Chiếc ghế đối diện vẫn để trống.",
        "intro": "Những dãy bàn xếp ngay ngắn, ngay ngắn quá mức. Kim đồng hồ đứng yên, nhưng nếu nín thở, bạn vẫn nghe tiếng tích tắc. Bụi phấn lơ lửng mà không rơi xuống. Trên chiếc bàn gần cửa sổ có một khoảng sạch hình chữ nhật. Ghế của Thanh kéo lệch ra, như thể nó vừa đứng dậy và sắp quay lại.",
        "background": "opening_classroom",
        "actions": [
            "opening_examine_desk",
            "opening_remember_opening",
            "opening_search_personal_items",
            "opening_complete_ritual",
        ],
        "navigation": ["opening_guard", "opening_infirmary", "opening_library", "opening_classroom_a", "opening_classroom_b", "opening_gate"],
    })

    register_location("opening_guard", {
        "name": "Phòng bảo vệ",
        "description": "Phòng trực cạnh cổng trường. Có dụng cụ, có sổ trực, không có người trực.",
        "intro": "Phòng bảo vệ nằm sát cổng. Cốc nước trên bàn đã cạn, để lại một vòng ố đậm. Những tờ báo cũ đều dừng ở cùng một ngày. Tủ dụng cụ khép hờ, vài cán gậy gỗ thò ra như những ngón tay. Chiếc ghế trực quay lưng về phía cửa sổ. Ai đó đã không muốn nhìn ra sân.",
        "background": "opening_guard_room",
        "actions": ["opening_pickup_guard_club", "opening_pickup_crowbar", "opening_read_guard_log"],
        "navigation": ["opening_location", "opening_gate", "opening_library"],
    })

    register_location("opening_infirmary", {
        "name": "Phòng y tế",
        "description": "Mùi thuốc sát trùng, và một mùi khác nằm dưới nó.",
        "intro": "Mùi thuốc sát trùng không át nổi mùi tanh bên dưới. Rèm trắng quanh giường khẽ phồng lên rồi xẹp xuống, đều đặn, như đang thở. Lọ thuốc lăn dưới sàn. Cuối phòng là thi thể nữ y tá, nằm giữa những nét vẽ dở dang. Bạn có cảm giác mình vừa làm gián đoạn một việc gì đó.",
        "background": "opening_infirmary",
        "actions": ["opening_pickup_medicine", "opening_examine_nurse_body", "opening_read_nurse_records"],
        "navigation": ["opening_location", "opening_classroom_a", "opening_classroom_b"],
    })

    register_location("opening_library", {
        "name": "Thư viện",
        "description": "Nơi Thanh tìm thấy tờ giấy.",
        "intro": "Thư viện chìm trong thứ ánh sáng vàng xám. Tiếng bước chân của bạn vang lại chậm mất nửa nhịp. Các hàng kệ đứng thẳng, chỉ vài cuốn sách nhô ra, như vừa có người lướt tay qua. Trên bàn đọc có một cuốn nhật ký gập trang. Thanh đã đứng ở đâu đó trong này, và có thứ gì đó đã để nó tìm thấy tờ giấy.",
        "background": "opening_library",
        "actions": ["opening_read_urban_legend", "opening_read_student_diary", "opening_read_ritual_guide", "opening_find_fragment_2"],
        "navigation": ["opening_location", "opening_guard", "opening_classroom_a"],
    })

    register_location("opening_classroom_a", {
        "name": "Phòng học A",
        "description": "Một lớp học bình thường, trừ chiếc tủ ở cuối phòng.",
        "intro": "Cửa sổ đóng kín, vậy mà tấm rèm vẫn lay. Trên bảng, những dòng phấn đã bị lau vội, chỉ còn đọc được chữ 'xin'. Một chiếc hộc tủ ở cuối lớp cong vênh khỏi khung, như bị đẩy từ bên trong. Tất cả bàn ghế trong phòng đều hơi xoay về phía nó.",
        "background": "opening_classroom_a",
        "actions": ["opening_break_fragment_3"],
        "navigation": ["opening_location", "opening_library", "opening_infirmary", "opening_classroom_b"],
    })

    register_location("opening_classroom_b", {
        "name": "Phòng học B",
        "description": "Lớp học cuối hành lang. Bạn không muốn đứng quay lưng về phía tấm bảng.",
        "intro": "Phòng học B nằm cuối hành lang, xa những lớp còn lại. Hoàng hôn chỉ chạm tới nửa căn phòng rồi dừng, như không dám đi tiếp. Góc sau tấm bảng tối hơn mức nó nên tối. Trên sàn có một vệt bụi bị quét thành đường cong. Vệt bụi đi vào góc đó, và không đi ra.",
        "background": "opening_classroom_b",
        "actions": ["opening_recover_fragment_1"],
        "navigation": ["opening_location", "opening_infirmary", "opening_classroom_a", "opening_gate"],
    })

    register_location("opening_gate", {
        "name": "Cổng trường",
        "description": "Lối ra duy nhất mà bạn biết.",
        "intro": "Sân trường mở ra dưới bầu trời đỏ. Bạn không có bóng. Cánh cổng sắt đứng ở cuối sân, phủ những vệt gỉ chảy dài. Phía bên kia đáng lẽ phải có đường, có đèn, có người. Chỉ có một khoảng tối phẳng lặng, và cảm giác rằng khoảng tối đó cũng đang nhìn vào đây.",
        "background": "opening_school_gate",
        "actions": ["opening_escape_school"],
        "navigation": ["opening_location", "opening_guard", "opening_classroom_b"],
    })
