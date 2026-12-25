init 0 python:
    # Items live in items.json, next to this file.
    load_items("scenarios/opening/items.json")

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
