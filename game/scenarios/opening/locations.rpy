init 0 python:
    register_location("opening_location", {
        "name": "Phòng học ban đầu",
        "description": "Phòng học trống nằm im dưới ánh hoàng hôn đỏ sẫm. Mặt bàn trước mặt sạch bụi thành một khoảng hình chữ nhật.",
        "intro": "Bạn tỉnh dậy giữa những dãy bàn học xếp ngay ngắn. Ánh chiều ngoài cửa sổ đỏ sẫm như bị phủ một lớp bụi; kim đồng hồ đứng yên, còn bụi phấn lơ lửng trên mặt bảng. Mặt bàn gần cửa sổ trống không, chỉ còn một khoảng sạch hình chữ nhật. Chiếc ghế đối diện bị kéo lệch, nhưng bạn không nhớ ai đã ngồi ở đó.",
        "background": None,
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
        "description": "Phòng bảo vệ cũ kỹ cạnh cổng trường, nơi cất dụng cụ và sổ trực.",
        "intro": "Phòng bảo vệ nằm sát cổng. Lớp sơn trên cánh cửa gỗ bong thành từng mảng; bên trong, chiếc bàn trực phủ bụi, một cốc nước đã cạn đặt cạnh những tờ báo cũ. Tủ dụng cụ khép hờ, để lộ vài cán gậy gỗ xếp lộn xộn. Mùi gỗ ẩm và giấy cũ đọng trong căn phòng lâu hơn mức bình thường.",
        "background": None,
        "actions": ["opening_pickup_guard_club", "opening_strength_training", "opening_read_guard_log"],
        "navigation": ["opening_location", "opening_gate", "opening_library"],
    })

    register_location("opening_infirmary", {
        "name": "Phòng y tế",
        "description": "Phòng y tế vẫn còn thuốc và hồ sơ. Thi thể nữ y tá nằm cạnh dấu vết của một nghi thức.",
        "intro": "Mùi thuốc sát trùng nhạt dần dưới mùi kim loại tanh. Rèm trắng quanh giường bệnh đã ngả màu; một ngăn tủ mở toang, lọ thuốc nằm lăn dưới sàn. Ở cuối phòng là thi thể nữ y tá. Những nét vẽ và giấy rách gần đó gợi lại một nghi thức, nhưng không đủ để giải thích ai đã chuẩn bị nó hay vì sao.",
        "background": None,
        "actions": ["opening_pickup_medicine", "opening_examine_nurse_body", "opening_read_nurse_records"],
        "navigation": ["opening_location", "opening_classroom_a", "opening_classroom_b"],
    })

    register_location("opening_library", {
        "name": "Thư viện",
        "description": "Những giá sách cũ lưu truyện đô thị, nhật ký học sinh và tài liệu trò chơi triệu hồi.",
        "intro": "Thư viện chìm trong thứ ánh sáng vàng xám lọt qua những ô kính cao. Các hàng kệ vẫn đứng thẳng, chỉ có vài quyển sách bị kéo lệch khỏi hàng. Mùi giấy khô và bụi phấn thoảng trong không khí. Trên chiếc bàn đọc gần cửa sổ có một cuốn nhật ký gập trang; phía cuối phòng, một ngăn sách dường như bị xếp sai thứ tự.",
        "background": None,
        "actions": ["opening_read_urban_legend", "opening_read_student_diary", "opening_read_ritual_guide", "opening_find_fragment_2"],
        "navigation": ["opening_location", "opening_guard", "opening_classroom_a"],
    })

    register_location("opening_classroom_a", {
        "name": "Phòng học A",
        "description": "Phòng học A còn những dấu vết rời rạc của học sinh từng sử dụng nơi này.",
        "intro": "Những dãy bàn trong phòng học A phủ một lớp bụi mỏng. Cửa sổ đóng kín nhưng tấm rèm vẫn khẽ lay, như có luồng gió lọt qua khe tường. Trên bảng còn những dòng phấn đã bị lau vội. Một chiếc hộc tủ sát cuối lớp cong lệch khỏi khung, nhưng cánh tủ không chịu mở.",
        "background": None,
        "actions": ["opening_break_fragment_3"],
        "navigation": ["opening_location", "opening_library", "opening_infirmary", "opening_classroom_b"],
    })

    register_location("opening_classroom_b", {
        "name": "Phòng học B",
        "description": "Phòng học B có một góc khuất khiến Main nhớ lại những giây phút nghi thức thất bại.",
        "intro": "Phòng học B nằm ở cuối hành lang, xa những lớp còn lại. Ánh hoàng hôn chỉ chạm tới nửa căn phòng; góc phía sau bảng chìm trong bóng tối. Trên sàn có một vệt bụi bị quét thành đường cong, nhưng bạn không biết đó là dấu chân hay chỉ là thứ gì bị kéo lê.",
        "background": None,
        "actions": ["opening_recover_fragment_1"],
        "navigation": ["opening_location", "opening_infirmary", "opening_classroom_a", "opening_gate"],
    })

    register_location("opening_gate", {
        "name": "Cổng trường",
        "description": "Cổng trường là lối thoát duy nhất. Sau khi hoàn thành nghi thức, hãy chọn action Chạy ra khỏi trường.",
        "intro": "Sân trường mở ra trước mặt, nhưng bầu trời đỏ sẫm khiến mọi thứ trông xa lạ. Cánh cổng sắt cao phủ những vệt gỉ. Phía bên kia không có con đường hay ánh đèn nào bạn nhận ra—chỉ là một khoảng tối phẳng lặng.",
        "background": None,
        "actions": ["opening_escape_school"],
        "navigation": ["opening_location", "opening_guard", "opening_classroom_b"],
    })
