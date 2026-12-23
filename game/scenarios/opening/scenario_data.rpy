init 0 python:
    register_item("handkerchief", {
        "name": "Khăn tay",
        "description": "Chiếc khăn tay bạn vẫn mang theo. Có một vết ố trên đó, hình dạng gợi nhớ một khuôn mặt. Bạn không nhớ là của ai.",
        "image": None,
        "icon": None,
        "item_type": "key_item",
        "effects": [],
        "stackable": False,
        "max_stack": 1,
    })

    register_item("ritual_coin", {
        "name": "Đồng xu nghi thức",
        "description": "Đồng xu của nghi thức. Để trong túi bao lâu nó cũng không ấm lên.",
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
            "description": "Mảnh giấy tìm được ở " + fragment_location + ". Mép rách hơi ẩm, như vừa mới bị xé.",
            "item_type": "key_item",
            "stackable": False,
            "max_stack": 1,
        })

    register_item("healing_medicine", {
        "name": "Thuốc hồi phục",
        "description": "Lọ thuốc còn nguyên niêm phong. Nhãn đề ngày của rất nhiều năm sau. Dùng từ túi đồ, không tốn lượt.",
        "item_type": "consumable",
        "effects": [{"type": "heal", "value": 1}],
        "stackable": True,
        "max_stack": 5,
    })

    register_item("guard_club", {
        "name": "Gậy phòng thân",
        "description": "Gậy gỗ nhẹ và chắc tay. Đánh dễ trúng, gây 2 sát thương. Trên cán có những vết răng.",
        "item_type": "equipment",
        "weapon": {"damage": 2, "hit_bonus": 1},
        "effects": [{"type": "stat_bonus", "stat": "strength", "value": 1}],
        "stackable": False,
        "max_stack": 1,
    })

    register_item("crowbar", {
        "name": "Xà beng",
        "weapon": {"damage": 3, "hit_bonus": 0},
        "description": "Thanh sắt nặng và lạnh, dùng để bẩy những thứ bị kẹt. Đánh khó trúng hơn gậy, nhưng gây 3 sát thương.",
        "item_type": "equipment",
        "effects": [{"type": "stat_bonus", "stat": "strength", "value": 2}],
        "stackable": False,
        "max_stack": 1,
    })

    register_clue("student_urban_legend", {
        "name": "Truyền thuyết nữ sinh ma",
        "description": "Một nữ sinh xuất hiện lúc chiều muộn và tấn công người còn ở lại trường. Không ai tả được khuôn mặt cô.",
    })
    register_clue("guard_log_sighting", {
        "name": "Ghi chép trong sổ trực",
        "description": "Bảo vệ nhiều lần thấy một nữ sinh ở hành lang phía đông sau khi trời tối. Lần nào tới nơi cũng không có ai.",
    })
    register_clue("school_bullying_record", {
        "name": "Ghi chép về bạo lực học đường",
        "description": "Một nữ sinh bị cả lớp làm nhục rồi không bao giờ quay lại trường. Tên cô đã bị cào nát khỏi trang giấy.",
    })
    register_clue("failed_nurse_ritual", {
        "name": "Dấu vết nghi thức tại phòng y tế",
        "description": "Nữ y tá chết giữa một nghi thức bỏ dở. Ký hiệu trên giấy của bà giống hệt hình khắc trên đồng xu.",
    })
    register_clue("ritual_memory", {
        "name": "Ký ức về nghi thức",
        "description": "Thanh đặt đồng xu vào giữa tờ giấy. Rồi đèn tắt, và tờ giấy bị xé làm ba mảnh, mỗi mảnh bay về một hướng trong trường.",
    })
    register_clue("nurse_records", {
        "name": "Ghi chú kẹp trong hồ sơ y tá",
        "description": "Ký hiệu trên đồng xu, kèm một câu được đồ đi đồ lại: 'Đặt vật đánh dấu ở điểm kết thúc.'",
    })
    register_clue("ritual_instruction", {
        "name": "Hướng dẫn nghi thức",
        "description": "Một tờ giấy ngả vàng mép hơi cháy, một nét mực dài, một đồng xu. Phần sau bước đặt đồng xu đã bị xé mất.",
    })
