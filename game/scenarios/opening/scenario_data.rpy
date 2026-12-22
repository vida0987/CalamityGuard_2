init 0 python:
    register_item("handkerchief", {
        "name": "Khăn tay",
        "description": "Chiếc khăn tay bạn mang theo. Dấu vết trên đó gợi nhớ một khuôn mặt nhưng ký ức còn mơ hồ.",
        "image": None,
        "icon": None,
        "item_type": "key_item",
        "effects": [],
        "stackable": False,
        "max_stack": 1,
    })

    register_item("ritual_coin", {
        "name": "Đồng xu nghi thức",
        "description": "Đồng xu từng được đặt trên tờ giấy nghi thức. Bạn vẫn mang nó trong túi.",
        "item_type": "key_item",
        "stackable": False,
        "max_stack": 1,
    })

    for fragment_id, fragment_name, fragment_location in (
        ("ritual_fragment_classroom_b", "Mảnh giấy nghi thức — Phòng học B", "Phòng học B"),
        ("ritual_fragment_library", "Mảnh giấy nghi thức — Thư viện", "Thư viện"),
        ("ritual_fragment_classroom_a", "Mảnh giấy nghi thức — Phòng học A", "Phòng học A"),
    ):
        register_item(fragment_id, {
            "name": fragment_name,
            "description": "Một trong ba mảnh giấy nghi thức bị cuốn tới " + fragment_location + ".",
            "item_type": "key_item",
            "stackable": False,
            "max_stack": 1,
        })

    register_item("healing_medicine", {
        "name": "Thuốc hồi phục",
        "description": "Thuốc tại phòng y tế có thể hồi 25 HP.",
        "item_type": "consumable",
        "stackable": True,
        "max_stack": 5,
    })

    register_item("guard_club", {
        "name": "Gậy phòng thân",
        "description": "Một gậy gỗ chắc chắn, hữu dụng khi đối đầu hoặc vượt qua vật cản.",
        "item_type": "equipment",
        "effects": [{"type": "stat_bonus", "stat": "strength", "value": 1}],
        "stackable": False,
        "max_stack": 1,
    })

    register_clue("student_urban_legend", {
        "name": "Truyền thuyết nữ sinh ma",
        "description": "Nữ sinh ma xuất hiện vào buổi chiều muộn và tấn công người còn ở lại trường.",
    })
    register_clue("school_bullying_record", {
        "name": "Ghi chép về bạo lực học đường",
        "description": "Nữ sinh từng học tại trường đã chết sau những hành vi bạo lực học đường.",
    })
    register_clue("failed_nurse_ritual", {
        "name": "Dấu vết nghi thức tại phòng y tế",
        "description": "Thi thể nữ y tá, tài liệu và dấu hiệu cho thấy bà từng chuẩn bị nghi thức.",
    })
    register_clue("ritual_instruction", {
        "name": "Hướng dẫn nghi thức",
        "description": "Tài liệu hướng dẫn nghi thức triệu hồi ma được lưu truyền trong thư viện.",
    })
