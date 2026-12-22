init 0 python:
    register_action("opening_examine_desk", {
        "name": "Kiểm tra bàn học",
        "type": "custom",
        "description": "Kiểm tra chỗ tờ giấy nghi thức từng được đặt.",
        "handler_label": "opening_action_examine_desk",
        "repeatable": False,
    })
    register_action("opening_remember_opening", {
        "name": "Cố gắng nhớ lại nghi thức",
        "type": "custom",
        "description": "Nhớ lại đồng xu trên tờ giấy và chuyện tờ giấy bị xé thành ba mảnh.",
        "handler_label": "opening_action_remember_opening",
        "test_id": "opening_remember_opening_test",
        "conditions": {"not_permanent_progress": ["memories", "ritual_invitation"]},
        "repeatable": False,
    })
    register_action("opening_search_personal_items", {
        "name": "Kiểm tra đồ cá nhân",
        "type": "custom",
        "description": "Tìm những vật dụng còn sót lại sau nghi thức.",
        "handler_label": "opening_action_search_personal_items",
        "repeatable": False,
    })
    register_action("opening_pickup_guard_club", {
        "name": "Nhặt gậy phòng thân",
        "type": "pickup",
        "description": "Nhặt gậy gỗ trong phòng bảo vệ.",
        "target_id": "guard_club",
        "before_text": "Bạn mở ngăn tủ. Mùi bụi gỗ khô bốc lên; giữa những cán dụng cụ xếp lộn xộn, một cây gậy vẫn còn chắc tay.",
        "result_text": "Bạn nhận được Gậy phòng thân.",
        "repeatable": False,
    })
    register_action("opening_strength_training", {
        "name": "Tập thử sức với vật nặng",
        "type": "custom",
        "description": "Một bài kiểm tra thể chất có thể tăng khả năng phá hộc tủ.",
        "handler_label": "opening_action_strength_training",
        "test_id": "opening_strength_training_test",
        "repeatable": False,
    })
    register_action("opening_read_guard_log", {
        "name": "Đọc sổ trực bảo vệ",
        "type": "custom",
        "description": "Tìm ghi chép về nữ sinh ma.",
        "handler_label": "opening_action_read_guard_log",
        "conditions": {"not_permanent_progress": ["lore", "guard_log_read"]},
        "repeatable": False,
    })
    register_action("opening_pickup_medicine", {
        "name": "Lấy thuốc hồi phục",
        "type": "pickup",
        "description": "Thuốc có thể hồi phục HP.",
        "target_id": "healing_medicine",
        "quantity": 2,
        "before_text": "Bạn kéo ngăn tủ y tế ra. Một vài lọ thuốc còn nguyên niêm phong, nằm cạnh khay kim loại lạnh ngắt.",
        "result_text": "Bạn nhận được 2 liều thuốc hồi phục.",
        "repeatable": False,
    })
    register_action("opening_examine_nurse_body", {
        "name": "Khảo sát thi thể nữ y tá",
        "type": "custom",
        "description": "Tìm dấu vết của nghi thức thất bại.",
        "handler_label": "opening_action_examine_nurse",
        "conditions": {"not_permanent_progress": ["lore", "failed_nurse_ritual"]},
        "repeatable": False,
    })
    register_action("opening_read_nurse_records", {
        "name": "Đọc hồ sơ và ghi chép y tá",
        "type": "custom",
        "description": "Liên kết tài liệu y tá với đồng xu và tờ giấy nghi thức.",
        "handler_label": "opening_action_read_nurse_records",
        "conditions": {"not_permanent_progress": ["lore", "nurse_records"]},
        "repeatable": False,
    })
    register_action("opening_read_urban_legend", {
        "name": "Đọc truyện đô thị",
        "type": "custom",
        "description": "Tìm hiểu truyền thuyết về nữ sinh ma.",
        "handler_label": "opening_action_read_urban_legend",
        "conditions": {"not_permanent_progress": ["lore", "student_urban_legend"]},
        "repeatable": False,
    })
    register_action("opening_read_student_diary", {
        "name": "Đọc nhật ký học sinh",
        "type": "custom",
        "description": "Đọc ghi chép liên quan đến vụ bạo lực học đường.",
        "handler_label": "opening_action_read_student_diary",
        "conditions": {"not_permanent_progress": ["lore", "school_bullying_record"]},
        "repeatable": False,
    })
    register_action("opening_read_ritual_guide", {
        "name": "Đọc tài liệu nghi thức",
        "type": "custom",
        "description": "Tìm hướng dẫn cho trò chơi triệu hồi ma.",
        "handler_label": "opening_action_read_ritual_guide",
        "conditions": {"not_permanent_progress": ["lore", "ritual_instruction"]},
        "repeatable": False,
    })
    register_action("opening_find_fragment_2", {
        "name": "Quan sát kỹ môi trường",
        "type": "custom",
        "description": "Lần theo cách sắp xếp bất thường của sách và tài liệu.",
        "handler_label": "opening_action_find_fragment_2",
        "test_id": "opening_fragment_2_test",
        "repeatable": False,
    })
    register_action("opening_break_fragment_3", {
        "name": "Phá hộc tủ",
        "type": "custom",
        "description": "Dùng sức mạnh để mở chiếc hộc tủ mắc kẹt trong Phòng học A.",
        "handler_label": "opening_action_break_fragment_3",
        "test_id": "opening_fragment_3_test",
        "repeatable": False,
    })
    register_action("opening_recover_fragment_1", {
        "name": "Dùng ý chí tìm mảnh giấy",
        "type": "custom",
        "description": "Nhớ lại tờ giấy bị cuốn tới góc phòng và tìm mảnh đầu tiên.",
        "handler_label": "opening_action_recover_fragment_1",
        "test_id": "opening_fragment_1_test",
        "repeatable": False,
    })
    register_action("opening_complete_ritual", {
        "name": "Ghép và hoàn thành nghi thức",
        "type": "custom",
        "description": "Ghép ba mảnh giấy và đặt đồng xu lên tờ nghi thức.",
        "handler_label": "opening_action_complete_ritual",
        "conditions": {
            "items": [
                "ritual_coin",
                "ritual_fragment_classroom_b",
                "ritual_fragment_library",
                "ritual_fragment_classroom_a",
            ],
        },
        "repeatable": False,
        "consumes_round": False,
    })
    register_action("opening_escape_school", {
        "name": "Chạy ra khỏi trường",
        "type": "custom",
        "description": "Lao qua cổng sau khi đã hoàn thành nghi thức.",
        "handler_label": "opening_action_escape_school",
        "conditions": {
            "temporary_state": {"opening_ritual_completed": True},
        },
        "repeatable": False,
        "consumes_round": False,
    })

