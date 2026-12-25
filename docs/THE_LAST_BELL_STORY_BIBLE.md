# THE LAST BELL — Story Bible

> **Trạng thái hình ảnh (2026-12-26):** Background, nhân vật (Thanh, Thanh sợ hãi, người phụ nữ), bốn quái vật và sáu sự kiện ngẫu nhiên đều đã có ảnh, tạo bằng ChatGPT theo phong cách flat vector và nằm trong `game/assets/images/`. Các prompt bên dưới là bản nháp cũ, chỉ để tham khảo. Nữ sinh ma chưa có ảnh.

## 1. Định hướng

**Thể loại:** Psychological Horror, Mystery, Exploration, Survival, Roguelike.  
**Hình thức:** Visual Novel có khám phá địa điểm, action, kiểm tra chỉ số và encounter.

Nhân vật chính (Main) là học sinh trung học. Thanh, cô bạn thuở nhỏ mê chuyện huyền bí, tìm thấy một tờ giấy nghi thức đáng ngờ trong thư viện và kéo Main ở lại lớp sau giờ tan học để thử. Main thấy chuyện này hơi ngớ ngẩn nhưng rảnh nên đồng ý. Nghi thức thất bại, khiến Main mắc kẹt trong một không gian kỳ lạ bên trong trường.

Main tỉnh lại trong phòng học trống dưới ánh hoàng hôn đỏ sẫm. Cậu không nhớ rõ những gì xảy ra trước đó. Tờ giấy nghi thức từng nằm trên bàn đã biến mất và bị xé thành ba mảnh, bị cuốn tới Phòng học B, Thư viện và Phòng học A. Cậu phải tìm đủ ba mảnh, dùng đồng xu hoàn thành nghi thức tại phòng đầu tiên rồi chạy ra cổng để thoát. Nếu ra cổng trước khi hoàn thành nghi thức, một màn chắn vô hình giữ cậu lại trong trường.

**Giọng kể:** ngôi thứ hai ("bạn"), kinh dị tâm lý. Câu ngắn, tả chi tiết cụ thể, rồi để một chi tiết sai lệch nhỏ ở cuối. Không giải thích, không dùng từ cảm thán, không nói thẳng "đáng sợ". Nỗi sợ đến từ việc Main không còn tin được trí nhớ và giác quan của mình. Lời thoại của Thanh suồng sã, xưng "tao/mày". Câu văn đang dùng nằm trong code; phần mô tả action ở mục 4 chỉ ghi ý chính.

Mỗi lần khám phá cần có nhịp kể tự nhiên, có không khí nhưng tiết chế. Không biến mọi vật dụng thành manh mối và không giải thích trước kết luận mà người chơi có thể tự rút ra.

## 2. Timeline

### Trước khi game bắt đầu
1. Một nữ sinh từng học tại trường chết vì bạo lực học đường. Về sau, học sinh truyền tai nhau câu chuyện về một nữ sinh ma xuất hiện lúc chiều muộn.
2. Nữ y tá chuẩn bị một nghi thức. Dấu vết về bà liên quan đến tờ giấy, đồng xu và các tài liệu, nhưng động cơ cuối cùng chưa được xác nhận.
3. Thanh tìm thấy tờ giấy nghi thức trong thư viện và kéo Main ở lại lớp sau giờ học để thử.
4. Thanh đặt đồng xu vào **giữa** tờ giấy, Main giữ tay lên trên. Nghi thức không hoàn tất đúng cách. Thanh nhìn vào một điểm sau vai Main, nói "Đừng quay lại", rồi đèn tắt.
5. Tờ giấy nghi thức duy nhất biến mất khỏi bàn rồi bị xé thành ba mảnh. Một mảnh bị cuốn tới Phòng học B, một tới Thư viện và một tới Phòng học A. Đồng xu vẫn trong túi Main.

### Đoạn mở đầu và hướng dẫn bài test
Đoạn mở đầu (`opening_prologue`) chạy khi bắt đầu scenario và có thể bỏ qua từ lần thứ hai. Trước khi Main giữ đồng xu, game hiện màn hướng dẫn bài test; sau đó là một Willpower test độ khó 5 có giải thích kết quả. Kết quả chỉ đổi lời kể, không ảnh hưởng HP hay số round. Respawn không chiếu lại đoạn này. Màn hướng dẫn có hai trang (bài test; thời gian, sự kiện và đánh quái), mở lại được bằng nút HELP.

### Mở đầu và các vòng chơi
1. Main tỉnh dậy trong phòng học ban đầu, chỉ nhớ rời rạc ánh đèn, tiếng giấy và đồng xu lạnh.
2. Cậu khám phá trường trong giới hạn 20 round, tìm ba mảnh giấy và thu thập thông tin.
3. Ở Phòng học B, Main dùng Willpower để nhớ lại luồng gió và tìm mảnh giấy; ở Thư viện, cậu dùng Knowledge để tìm mảnh; ở Phòng học A, cậu dùng Strength phá chiếc tủ để lấy mảnh cuối.
4. Main trở về phòng học ban đầu, ghép ba mảnh và đặt đồng xu để hoàn thành nghi thức.
5. Chỉ sau khi hoàn thành nghi thức, Main mới có thể chạy qua cổng và thoát. Đi tới cổng sớm, cậu chỉ gặp một màn chắn không thể vượt qua.
6. Nếu Main chết vì HP hoặc hết thời gian, run được reset. Death Count được giữ lại; không có chỉ số Spirit.

### Kết thúc
Main ghép ba mảnh, đặt đồng xu tại vị trí kết thúc và hoàn thành nghi thức. Hoàng hôn kỳ dị tan đi, trường trở lại bình thường. Main ra khỏi cổng và gặp một người phụ nữ thuộc Cục Quản lý Hiện tượng Siêu nhiên.

## 3. Nhân vật

### Main
- Học sinh trung học, có tình cảm với một nữ sinh.
- Tham gia nghi thức theo lời rủ của Thanh.
- Không nhớ toàn bộ sự kiện sau khi tỉnh lại.
- Khôi phục ký ức bằng Willpower; ký ức phải hé lộ từng phần.
- Ba chỉ số khám phá: Physical/Strength, Intelligence/Knowledge, Willpower. HP là chỉ số sinh tồn, chịu cả sát thương vật lý lẫn tinh thần; không sử dụng Spirit.

### Thanh
- Bạn thuở nhỏ của Main, mê những thứ huyền bí. Tìm thấy tờ giấy trong thư viện và rủ Main thử nghi thức.
- Xuất hiện trong đoạn mở đầu, sau đó chỉ còn qua ký ức và ảo giác.
- Số phận sau khi nghi thức thất bại chưa được xác nhận. Ở ending, Main ra khỏi trường một mình và suýt không nhớ ra tên Thanh.

### Nữ sinh ma
- Linh hồn của một nữ sinh từng chết vì bạo lực học đường.
- Là thực thể nguy hiểm trong trường; không phải nữ y tá.
- Không xuất hiện trực tiếp trong bản hiện tại; chỉ được biết qua sổ trực, truyện đô thị và nhật ký.
- Không tham gia chiến đấu. Quái vật ở mục 7.1 là những thực thể khác, không phải cô.

### Nữ y tá
- Đã chuẩn bị nghi thức và có liên hệ với giấy, đồng xu, tài liệu.
- Thi thể ở phòng y tế cùng dấu vết nghi thức thất bại.
- Vai trò được hé lộ qua hồ sơ, ghi chép và hiện trường; không có lời giải thích trực tiếp.
- Mục đích cuối cùng chưa được xác nhận, không tự suy diễn.

### Người phụ nữ ở ending
- Tự giới thiệu là thành viên Cục Quản lý Hiện tượng Siêu nhiên.
- Danh tính, tên và nhiệm vụ cụ thể chưa được xác nhận.

## 4. Chín địa điểm và kịch bản action

Đường đi giữa các phòng được chọn qua **MAP**: một bản đồ trường toàn màn hình, mỗi phòng là một nút tròn, các phòng đi tới nhau được nối bằng một đường kẻ. Chỉ bấm được phòng nối trực tiếp với phòng đang đứng. Mỗi lần vào phòng, intro location được trình bày trước; bấm chuột để sang phần tiếp theo. Mọi phòng đều có hành động **Nhìn quanh** để xem lại intro, không tốn round và không gây sự kiện.

### 4.1. Phòng học ban đầu

**Visual Reference:** Prompt background 12.2. Không có ma nữ ở background này.

**Không khí:** Những dãy bàn nằm im dưới ánh hoàng hôn đỏ sẫm. Bụi phấn còn lơ lửng gần bảng, đồng hồ không chạy. Một chiếc ghế đối diện bị kéo lệch; Main không nhớ ai đã ngồi đó.

**Action — Kiểm tra bàn học (không cần test):**  
Main kéo ghế sát bàn. Mặt gỗ phủ bụi, chỉ còn một khoảng sạch hình chữ nhật nơi tờ giấy từng được đặt. Không có mảnh giấy nào còn lại; đồng xu trong túi lạnh buốt khi cậu chạm tay vào.

**Kết quả:** Xác nhận tờ giấy đã biến mất. Inventory ban đầu chỉ có đồng xu và khăn tay.

**Action — Cố gắng nhớ lại nghi thức (Willpower):**  
Main nhắm mắt và lần theo ký ức. Khi thành công, cậu nhớ đồng xu từng được đặt trên tờ giấy nghi thức ở chiếc bàn này. Tờ giấy biến mất; một luồng gió xé nó thành ba mảnh và cuốn chúng tới những nơi khác nhau trong trường. Khi thất bại, chỉ còn tiếng giấy sột soạt và một giọng nói quen thuộc.

**Kết quả:** Ký ức được lưu permanent khi phục hồi thành công. Không tự cấp mảnh giấy.

**Action — Kiểm tra đồ cá nhân (không cần test):**  
Main kiểm tra túi áo và ngăn bàn. Cậu nhận ra khăn tay, vài món đồ cá nhân và đồng xu vẫn còn. Không có thêm vật dụng nổi bật nào.

### 4.2. Phòng bảo vệ

**Visual Reference:** Prompt background 12.3; composite encounter 12.11 nếu ma xuất hiện.

**Không khí:** Phòng nhỏ nằm sát cổng. Sơn cửa gỗ bong thành mảng; bàn trực phủ bụi, bên cạnh là cốc rỗng và báo cũ. Tủ dụng cụ khép hờ, lộ ra những cán gậy lộn xộn. Mùi gỗ ẩm và giấy cũ đọng trong phòng.

**Action — Nhặt gậy phòng thân (không cần test):**  
Main mở tủ. Một lớp bụi gỗ bay lên; giữa dụng cụ xếp lệch có một cây gậy vẫn chắc tay.  
**Kết quả:** Nhận Gậy phòng thân; vật phẩm cho +1 Strength khi còn trong inventory.

**Action — Lấy xà beng (không cần test):**  
Main kéo chiếc hộp dụng cụ khỏi lối đi. Dưới lớp giẻ dính dầu là một thanh xà beng, nặng và lạnh.  
**Kết quả:** Nhận Xà beng; vật phẩm cho +2 Strength khi còn trong inventory.

**Action — Đọc sổ trực (không cần test):**  
Main phủi bụi và mở những trang cuối. Các dòng thường ngày ghi giờ tan học, phòng đã khóa và tiếng động phải kiểm tra lại. Một ghi chú nhắc nữ sinh xuất hiện sau khi trời tối; dòng dưới khuyên học sinh rời trường trước hoàng hôn. Không có tên người viết hay lời giải thích.  
**Kết quả:** Mở lore về truyền thuyết nữ sinh ma; thông tin đọc được giữ permanent.

### 4.3. Phòng y tế

**Visual Reference:** Prompt background 12.4; composite encounter 12.12 nếu ma xuất hiện. Không vẽ thi thể nữ y tá trong background.

**Không khí:** Mùi thuốc sát trùng yếu dần dưới mùi kim loại tanh. Rèm giường ngả màu, ngăn tủ mở toang và vài lọ thuốc lăn trên sàn. Cuối phòng là thi thể nữ y tá; giấy rách và nét vẽ quanh đó gợi một nghi thức nhưng không nói rõ ai muốn làm gì.

**Action — Lấy thuốc hồi phục (không cần test):**  
Main kéo ngăn tủ y tế. Một vài lọ còn niêm phong, nằm cạnh khay kim loại lạnh.  
**Kết quả:** Nhận hai liều thuốc hồi phục.

**Action — Khảo sát thi thể (không cần test):**  
Main giữ khoảng cách với thi thể. Trên những trang giấy rách có nét mực giống ký hiệu trên đồng xu; vài dấu kéo lê và nét vẽ đứt quãng quanh chân giường. Không có lời giải thích hoàn chỉnh.  
**Kết quả:** Lưu dấu vết nghi thức tại phòng y tế; không xác định động cơ của nữ y tá.

**Action — Đọc hồ sơ y tá (không cần test):**  
Main lật qua phiếu khám và ghi chép công việc bình thường. Một tờ rời kẹp giữa hai hồ sơ có sơ đồ cùng ký hiệu trên đồng xu và dòng: “Đặt vật đánh dấu ở điểm kết thúc.” Không rõ ai viết ghi chú.  
**Kết quả:** Ghi nhớ tài liệu; manh mối được giữ permanent.

### 4.4. Thư viện

**Visual Reference:** Prompt background 12.5.

**Không khí:** Ánh sáng vàng xám lọt qua kính cao. Các hàng kệ đứng thẳng, chỉ vài cuốn bị kéo lệch. Mùi giấy khô và bụi phấn phảng phất. Một cuốn nhật ký bị gập trang; cuối phòng có khu vực sách xếp không đều.

**Action — Đọc truyện đô thị (không cần test):**  
Main kéo một cuốn sách mỏng khỏi kệ. Trang giấy sần vì ẩm; lời đồn kể về một nữ sinh thường xuất hiện lúc chiều muộn và tấn công người còn ở trường. Những lời kể không thống nhất về diện mạo.  
**Kết quả:** Lưu lore về truyền thuyết; không xem lời đồn là sự thật đã được xác nhận.

**Action — Đọc nhật ký học sinh (không cần test):**  
Trang được gập kể về một nữ sinh bị cô lập và làm nhục trong lớp. Những dòng cuối chỉ nói cô không trở lại trường; tên không được ghi đầy đủ. Ngày tháng gần với thời điểm trong lời đồn.  
**Kết quả:** Lưu thông tin liên quan đến bạo lực học đường; người chơi tự kết nối với truyền thuyết.

**Action — Đọc hướng dẫn trò triệu hồi (không cần test):**  
Tờ hướng dẫn nằm trong một quyển sách cũ, mô tả một tờ giấy duy nhất và một đồng xu. Mép giấy bị rách nên hướng dẫn không trọn vẹn; không có lời giải thích ai đã chuẩn bị nó hoặc tại sao.  
**Kết quả:** Lưu tài liệu nghi thức.

**Action — Tìm mảnh giấy (Knowledge):**  
Main so sánh khoảng trống giữa sách với độ dày những tập hồ sơ kế bên. Một cuốn bị đẩy sâu bất thường, để lộ mép giấy mắc phía sau. Thành công giúp cậu lấy mảnh; thất bại chỉ phát hiện các cuốn xếp lệch.  
**Kết quả:** Nhận mảnh Thư viện. Vị trí đã phát hiện được giữ lại để lần sau tìm nhanh hơn.

### 4.5. Phòng học A

**Visual Reference:** Prompt background 12.6.

**Không khí:** Bụi mỏng phủ các dãy bàn. Cửa sổ đóng nhưng rèm khẽ lay. Những dòng phấn trên bảng đã bị lau vội. Một hộc tủ ở cuối lớp cong khỏi khung và không chịu mở.

**Action — Phá tủ để lấy mảnh (Strength):**  
Main dùng sức bẩy cánh tủ cong khỏi khung. Thành công làm chốt bật ra và để lộ mảnh giấy mắc dưới đáy; thất bại khiến cánh tủ rung nhưng vẫn kẹt.  
**Kết quả:** Nhận mảnh Phòng học A; thất bại cho phép thử lại.

### 4.6. Phòng học B

**Visual Reference:** Prompt background 12.7.

**Không khí:** Phòng ở cuối hành lang, xa các lớp khác. Nửa căn phòng còn chút ánh chiều; góc sau bảng chìm trong bóng. Một vệt bụi cong trên sàn không rõ là dấu chân hay vật bị kéo.

**Action — Dùng ý chí tìm mảnh giấy (Willpower):**  
Main nhắm mắt và lần theo luồng gió trong ký ức. Khi thành công, cậu nhớ một mảnh bị cuốn vào góc khuất sau bảng, đi tới đó và nhặt mảnh giấy. Khi thất bại, vị trí vẫn không rõ.  
**Kết quả:** Nhận mảnh Phòng học B; ký ức về vị trí được giữ lại để lần sau tìm nhanh hơn.

### 4.7. Cổng trường

**Visual Reference:** Prompt background 12.8. Không có ma nữ ở đây.

**Không khí:** Sân trường mở ra dưới bầu trời đỏ sẫm. Cổng sắt phủ gỉ. Phía bên kia không có con đường hay ánh đèn Main nhận ra, chỉ là một khoảng tối phẳng lặng.

**Nếu nghi thức chưa hoàn tất:** Một màn chắn vô hình, lạnh và cứng chặn trước cổng. Main không chết và không mất round, nhưng không ra được. Đồng xu lạnh buốt gợi ý rằng có việc còn dang dở.

**Nếu nghi thức đã hoàn tất:** Action **Chạy ra khỏi trường** xuất hiện. Chọn action này để chạy qua cổng và bắt đầu ending.

### 4.8. Trở về phòng học ban đầu

**Action — Ghép và hoàn thành nghi thức (không cần test):**  
Khi có đủ ba mảnh và đồng xu, Main trở lại chiếc bàn, ghép các mép rách thành tờ giấy ban đầu rồi chọn nơi đặt đồng xu: giữa tờ giấy, điểm bắt đầu hoặc điểm kết thúc của nét mực. Ký ức nói đồng xu từng nằm ở giữa, nhưng đó là lần nghi thức thất bại; ghi chú trong hồ sơ y tá chỉ ra đáp án đúng là điểm kết thúc. Chọn sai tốn tổng cộng 2 round và được chọn lại. Khi đúng, ánh đỏ dịu xuống và màn chắn trước cổng tan đi.  
**Kết quả:** Đánh dấu nghi thức hoàn tất. Main phải tự đi tới cổng để chạy thoát.

### 4.9. Phòng thí nghiệm hóa

Phòng phụ, không có mảnh giấy hay manh mối. Nối với phòng học ban đầu, Phòng học A và Phòng y tế.

**Không khí:** Chai lọ ngổn ngang, chất lỏng khô thành vệt, áo blouse khẽ đung đưa dù cửa đóng kín, chân ghế nào cũng có vết gặm còn mới.

**Chuột Đêm:** chờ sẵn và tấn công mỗi lần Main bước vào, cho tới khi bị giết hoặc bị đẩy sang phòng khác. Không xuất hiện sau khi nghi thức hoàn thành.

**Action — Lấy chai axit (không cần test):** nhận 2 Chai axit.

**Action — Lấy bông băng (không cần test):** nhận 1 Bông băng, hồi 1 HP.

### 4.10. Phòng giáo viên

Phòng cố ý để trống: không có action, vật phẩm hay manh mối. Nối với phòng học ban đầu, Phòng bảo vệ và Thư viện. Vẫn dùng sự kiện ngẫu nhiên chung.

**Không khí:** Bàn họp dài trống trơn, ghế đẩy ngay ngắn, tủ hồ sơ đóng kín. Mọi người đã dọn đi hết, như thể họ biết trước.

## 5. Ba mảnh nghi thức và đồng xu

| Thành phần | Nơi tìm | Cách có được |
|---|---|---|
| Mảnh Phòng học B | Phòng học B | Willpower test nhớ lại vị trí rồi tìm thấy ngay |
| Mảnh Thư viện | Thư viện | Knowledge test nhận ra chỗ xếp sách bất thường |
| Mảnh Phòng học A | Phòng học A | Strength test phá chiếc tủ bị kẹt |
| Đồng xu | Main mang theo từ đầu | Không cần tìm thêm |

Chỉ có **một** nghi thức và **một** tờ giấy ban đầu; tờ giấy bị xé thành ba mảnh. Không có mảnh nào trong inventory lúc bắt đầu.

## 6. Chỉ số và kiểm tra

Chỉ số ban đầu: Knowledge 5, Strength 4, Willpower 5, HP 5. Các con số được giữ nhỏ để mỗi buff +1 đều có giá trị.

- **Physical / Strength:** phá chiếc tủ ở Phòng học A và các hành động cần sức.
- **Intelligence / Knowledge:** phân tích tài liệu và vị trí sách để tìm mảnh 2.
- **Willpower:** khôi phục ký ức ở phòng học B và đối mặt áp lực tâm lý.

Không bắt buộc test cho mọi tương tác. Kiểm tra phải thay đổi phương pháp khám phá hoặc tạo rủi ro có ý nghĩa.
Manh mối làm bài test dễ hơn, nhưng không bắt buộc:

| Test | Độ khó | Chuẩn bị |
|---|---|---|
| Mảnh Thư viện (Knowledge 5) | 6 | Đọc tài liệu nghi thức: +2 |
| Mảnh Phòng học B (Willpower 5) | 6 | Nhớ lại nghi thức: +2 |
| Mảnh Phòng học A (Strength 4) | 5 | Gậy phòng thân: +1; Xà beng: +2 |

Mỗi bài test có hoạt cảnh tráo bài, rút một lá và lật lên; HP chỉ thay đổi sau khi lá bài đã lật. Lá bài không có tên, chỉ có số hoặc biểu tượng. Sau mỗi lần rút bài, hiển thị lá đã rút, tổng điểm so với độ khó và kết quả: thành công vượt bao nhiêu điểm hoặc thất bại thiếu bao nhiêu điểm. Lá thành công/thất bại tự động phải được ghi rõ nếu kết quả lá bài ghi đè điểm số.

## 7. Màn chắn tại cổng

Trước khi nghi thức hoàn thành, một màn chắn vô hình giữ Main trong trường. Đến cổng tốn 1 round như mọi lần di chuyển, nhưng màn chắn không gây chết. Hoàn thành nghi thức làm màn chắn tan đi, và Main có thể chạy qua cổng để thoát. Nữ sinh ma không xuất hiện ở đây.

### 7.1. Sự kiện ngẫu nhiên

Cứ 5 round có một sự kiện gây hại, xảy ra ngay sau action hoặc lần di chuyển của Main, tại phòng Main đang đứng. Sự kiện hiện trong một cửa sổ nhỏ: tiêu đề, ảnh, mô tả, nút chọn. Trong mỗi phòng, sự kiện không lặp lại cho tới khi hết danh sách. Sự kiện dừng hẳn khi nghi thức hoàn thành.

| Nơi | Sự kiện | Cách xử lý |
|---|---|---|
| Thư viện | Kệ sách đổi chỗ | Knowledge test độ khó 6, thất bại mất 1 HP |
| Phòng học B | Khuôn mặt bị xoá, Giọng của Thanh, Tên trên tường, Chuông tan học | Willpower test độ khó 6, thất bại mất 1 HP |
| Phòng học A | Một trong ba quái vật bên dưới | Đánh hoặc đẩy, dùng Strength |
| Các nơi khác | Hơi thở sau gáy | Mất thẳng 1 HP |

"Khuôn mặt bị xoá" là ảo ảnh, không phải Nữ sinh ma xuất hiện thật.

### 7.2. Đánh quái

| Quái vật | Máu | Độ khó khi đánh | Sát thương |
|---|---|---|---|
| Bóng học sinh | 1 | 5 | 1 |
| Hình nhân bụi phấn | 2 | 3 | 1 |
| Thứ trong tủ | 3 | 4 | 1 |
| Chuột Đêm (chờ ở Phòng thí nghiệm hóa) | 1 | 4 | 1 |

| Vũ khí | Sát thương | Cộng khi đánh |
|---|---|---|
| Tay không (khi chưa có vũ khí) | 1 | 0 |
| Gậy phòng thân | 2 | +1 Strength |
| Xà beng | 3 | 0 |
| Chai axit (ném, dùng một lần) | 2 | Luôn trúng, không cần test |

- Quái ở trong phòng nào thì chặn phòng đó: Main không thể khám phá hay làm gì khác, chỉ có thể đánh, đẩy nó đi, hoặc chạy. Điều này áp dụng cho cả quái sống sẵn ở đó, quái bị đẩy tới và quái bị bỏ lại khi chạy; bước vào phòng là gặp ngay.
- Trận đánh kéo dài tới khi quái chết, bị đẩy đi, Main chạy, hoặc Main chết. Đánh và đẩy không tốn thêm round. Không dùng được thuốc giữa trận.
- **Chạy khỏi phòng:** Main chọn một phòng kề bên, tốn 1 round như di chuyển, không mất HP. Quái ở lại phòng cũ với vết thương hiện có.
- **Đánh:** Strength test; đạt thì quái mất máu theo vũ khí. Quái còn sống sau lượt của Main thì đánh trả, Main mất 1 HP. Quái chết không quay lại trong run đó, và sự kiện kế tiếp bị bỏ qua.
- **Đẩy đi chỗ khác:** Strength test độ khó 4, vũ khí không giúp gì. Đạt thì quái sang một phòng kề bên, giữ nguyên vết thương và chờ ở đó. Trượt thì Main mất 1 HP.
- Khi đánh quái, chỉ tính Strength gốc và điểm cộng của vũ khí đang chọn. Điểm +1/+2 Strength của gậy và xà beng trong inventory chỉ dùng cho các test khác.

### 7.3. Sách gây hại và thuốc

**Sách gây hại:** đọc truyện đô thị (độ khó 5), nhật ký học sinh (6) và tài liệu nghi thức (5) luôn cho manh mối, sau đó phải qua một Willpower test để tránh mất 1 HP vì sát thương tinh thần.

**Thuốc hồi phục và Bông băng:** dùng từ Inventory, hồi 1 HP mỗi món, không tốn round.

## 8. Thời gian, cái chết và vòng lặp

- Mỗi run có tối đa 20 round; một round tương đương khoảng ba phút, tổng cộng một giờ.
- Trừ **Nhìn quanh**, mọi action đều tốn 1 round, kể cả đọc tài liệu và hoàn thành nghi thức. Mỗi lần di chuyển qua MAP cũng tốn 1 round. Lời thoại, mở giao diện và dùng thuốc không tốn round.
- HP hoặc số round còn lại về 0 đều làm Main chết. Không có chỉ số Spirit.
- Đi tới cổng trước khi hoàn tất nghi thức không làm Main chết; màn chắn chỉ giữ cậu lại.
- Khi chết, Death Count tăng một lần. Respawn ở phòng học ban đầu, khôi phục HP/stats/inventory và trạng thái gameplay ban đầu, đồng thời reset thời gian về mức tối đa.
- Permanent progression không bị reset khi respawn: ký ức đã phục hồi, lore và tài liệu đã biết. Manh mối permanent tiếp tục xuất hiện trong Journal.
- Inventory run được reset theo cấu hình ban đầu; các mảnh giấy vật lý phải được tìm lại.

## 9. Mystery và nhịp hé lộ

1. **Phòng học ban đầu:** Main biết mình tỉnh dậy sau một sự việc chưa nhớ rõ; đồng xu còn trong túi nhưng tờ giấy đã biến mất.
2. **Cổng:** nếu đến quá sớm, màn chắn cho biết không thể rời trường bằng cách thông thường; không giải thích nguồn gốc ở đây.
3. **Thư viện và phòng bảo vệ:** truyền thuyết cùng sổ trực cung cấp các lời kể về bóng nữ sinh.
4. **Nhật ký học sinh:** gợi liên hệ với bạo lực học đường, nhưng không nêu đầy đủ tên hoặc toàn bộ sự việc.
5. **Phòng học A/B và Thư viện:** người chơi dùng ba kiểu khám phá khác nhau cho ba mảnh giấy: Knowledge, Strength, Willpower.
6. **Phòng y tế:** thi thể và hồ sơ cung cấp các dấu vết liên quan nữ y tá, giấy và đồng xu. Không có lời thú nhận hay kết luận trực tiếp.
7. **Ending:** nghi thức phá vỡ trạng thái mắc kẹt; sự tồn tại của Cục Quản lý Hiện tượng Siêu nhiên mở hướng phát triển tiếp theo, không giải đáp toàn bộ mystery.

## 10. Ending

**Điều kiện:** Main đã ghép đủ ba mảnh và đồng xu tại phòng học ban đầu, sau đó đi tới cổng trường.

Main chạy qua cổng sau khi hoàn thành nghi thức. Tiếng chuông vang lên, hoàng hôn đỏ sẫm phai đi và trường trở lại bình thường. Một người phụ nữ chờ bên ngoài, tự giới thiệu thuộc Cục Quản lý Hiện tượng Siêu nhiên. Câu chuyện kết thúc ở cuộc gặp này.
Sau phần kết, màn hình ending xác nhận người chơi đã thoát khỏi vòng lặp và đưa họ về màn chọn kịch bản; không tiếp tục gameplay trong trường.

## 11. Những chi tiết chưa được xác nhận

- Số phận của Thanh.
- Danh tính và động cơ cuối cùng của nữ y tá.
- Danh tính của người phụ nữ thuộc Cục Quản lý Hiện tượng Siêu nhiên.

## 12. Visual Reference — prompt sản xuất

### 12.1. Art direction dùng chung

Áp dụng đoạn chỉ dẫn này cho bảy background địa điểm (12.2–12.8); hai cảnh 12.12 và 12.13 có ánh sáng riêng: **16:9 widescreen, anime visual novel background, hand-painted cinematic environment, psychological horror and mystery, empty abandoned school during the recurring red-orange sunset, restrained supernatural unease, warm sunset light sharply contrasted with cool deep shadows, wide readable composition with clear foreground/midground/background, detailed but uncluttered, consistent architecture and color grading across the set, no characters, no people, no silhouettes, no ghosts, no readable text, no labels, no watermark, no UI, no borders.**

Không thêm vật phẩm cốt truyện chưa được xác nhận. Tránh chữ giả trên sách, bảng, hồ sơ và nhãn thuốc. Background chỉ mô tả môi trường ở trạng thái không có ma nữ.

### 12.2. Background — Phòng học ban đầu

**Asset dự kiến:** `opening_classroom_bg.png`  
**Prompt:**  
`16:9 widescreen anime visual novel background, wide view from the entrance of an empty old Japanese high-school classroom, orderly rows of wooden student desks, one chair pulled slightly out near the window, one desk with a clean rectangular dust-free area where a sheet of paper used to rest, chalkboard with faint chalk dust, a stopped wall clock, large windows showing an unnatural deep red-orange sunset. Keep the desks and board readable, leave uncluttered space in the lower foreground for VN text. Psychological horror through stillness and long cool shadows, warm sunset versus blue-gray interior shade, restrained and atmospheric. No paper fragment, no people, no silhouettes, no ghost, no readable writing, no extra props, no text, no watermark, no UI.`

### 12.3. Background — Phòng bảo vệ

**Asset dự kiến:** `opening_guard_room_bg.png`  
**Prompt:**  
`16:9 widescreen anime visual novel background, wide interior view of a small school security guard room beside the main gate, worn wooden door with peeling paint, dusty duty desk with a plain empty cup and a few old unreadable newspapers, partly open tool cabinet with several wooden staffs visible inside, a metal toolbox in the corner, the duty chair turned with its back to the window, quiet neglected room. Red-orange sunset enters from a small window while cool deep shadows gather under the desk and cabinet. Psychological horror mystery, hand-painted background consistent with the same empty school environment, clear spatial layout. No guard, no people, no silhouettes, no ghost, no readable text, no unconfirmed weapons or equipment, no watermark, no UI.`

### 12.4. Background — Phòng y tế

**Asset dự kiến:** `opening_infirmary_bg.png`  
**Prompt:**  
`16:9 widescreen anime visual novel background, wide view inside an empty school infirmary, a few curtained examination beds, one cloth-covered examination table, one open medicine cabinet, a small number of plain medicine bottles on the floor, a cold metal tray and scattered torn papers near the far bed, the far bed fully hidden behind a closed white curtain, faint incomplete ritual-like marks on the floor without legible symbols. Red-orange sunset through the window contrasts with sterile blue-gray shadows. Psychological horror, subdued, no gore, organized readable composition with a clear far end of the room for encounter staging. Absolutely no body, no nurse, no people, no silhouettes, no ghost, no readable labels or text, no extra medical equipment, no watermark, no UI.`

### 12.5. Background — Thư viện

**Asset dự kiến:** `opening_library_bg.png`  
**Prompt:**  
`16:9 widescreen anime visual novel background, wide establishing view of a quiet old school library, tall glass windows, orderly long bookshelves with only a few books slightly misaligned, one reading table near the window with a closed diary whose pages have a folded corner, an unevenly arranged shelf section in the far part of the room. Dusty yellow-gray daylight is overtaken by a red-orange sunset glow; cool shadows between shelves create depth without hiding the layout. Psychological horror mystery, hand-painted visual novel background, leave a clear distant aisle for encounter staging. No librarian, no students, no silhouettes, no ghost, no readable book titles or text, no extra clues, no watermark, no UI.`

### 12.6. Background — Phòng học A

**Asset dự kiến:** `opening_classroom_a_bg.png`  
**Prompt:**  
`16:9 widescreen anime visual novel background, wide view of a second empty high-school classroom, dusty rows of desks, chalkboard with faint hurriedly erased marks but no legible writing, closed windows and a curtain slightly lifted as if by a weak draft, one warped jammed wooden locker at the far end of the room, bulging as if pushed from inside, every desk and chair subtly angled toward it. Red-orange sunset light cuts across the floor; cool shadow defines the far corner and locker without obscuring them. Psychological horror, restrained and quiet, same architectural style and color grading as the other school backgrounds. No people, no silhouettes, no ghost, no visible ritual fragment, no extra clues, no text, no watermark, no UI.`

### 12.7. Background — Phòng học B

**Asset dự kiến:** `opening_classroom_b_bg.png`  
**Prompt:**  
`16:9 widescreen anime visual novel background, wide view of an isolated empty classroom at the end of a school corridor, half the room touched by the last red-orange sunset light and the far corner behind the chalkboard falling into deep cool shadow, a subtle curved disturbance in the dust on the floor leading toward the corner, ordinary desks kept sparse and believable. Make the hidden corner clearly visible as a search area while retaining a readable wide composition. Psychological horror and mystery, hand-painted anime VN background, same school architecture and palette as companion locations. No people, no silhouettes, no ghost, no visible paper fragment, no extra clue objects, no readable text, no watermark, no UI.`

### 12.8. Background — Cổng trường

**Asset dự kiến:** `opening_school_gate_bg.png`  
**Prompt:**  
`16:9 widescreen anime visual novel background, wide empty school courtyard facing a tall rusted iron gate, the school buildings and courtyard framing the composition, unnatural deep red-orange sunset overhead, beyond the gate only a flat dark indistinct void with no recognizable road, buildings or lights. Psychological horror mystery through scale, silence and an impossible boundary, restrained lighting, clear open space near the far side of the courtyard for a distant character overlay. Consistent hand-painted anime VN background style and color grading. No people, no silhouettes, no ghost, no cars, no additional props, no readable text, no watermark, no UI.`

### 12.9. Sprite — Nữ sinh ma (concept chưa được duyệt)

**Asset dự kiến:** `opening_ghost_sprite.png`, transparent PNG with alpha. Chưa có thiết kế nhân vật nào được xác nhận trước đó; prompt này chỉ là đề xuất concept, không phải canon cho đến khi được duyệt.  
**Prompt:**  
`Create one reusable full-body anime visual novel character sprite of the supernatural female student ghost described in The Last Bell. A teenage girl in a simple older-style school uniform, restrained and tragic rather than monstrous, desaturated cool palette, long dark hair partially obscuring an indistinct face, subtle supernatural fading at the lower hem, quiet unsettling posture, no gore, no weapons, no props, no visible injury. Front three-quarter view, neutral standing pose, silhouette and clothing readable at VN sprite scale. Isolated character only on a truly transparent alpha background, no floor, no cast shadow, no scenery, no text, no watermark. Preserve this exact approved design and clothing for any later expressions or poses; do not generate alternate appearances.`

### 12.10. Composite reference — ma nữ tại cổng

> **Hiện không dùng:** cổng trường giờ có màn chắn, ma nữ không xuất hiện ở đây. Giữ prompt để tham khảo.

Composite này chỉ là hướng dẫn bố trí layer sau khi có background và sprite riêng. Dùng `opening_ghost_sprite.png` riêng trên nền cổng; không vẽ ma nữ cố định vào background. Trong game, cô chỉ xuất hiện ở cổng nếu Main đến trước khi hoàn thành nghi thức.

**Cổng trường, Main đến quá sớm (asset dự kiến: `opening_gate_ghost_composite.png`):**  
`Use opening_school_gate_bg.png as the unchanged background and place the approved opening_ghost_sprite.png as a separate transparent layer at the far side of the courtyard near the rusted gate. Keep her small in frame and distant, readable but not dominant; match the sunset rim light and perspective. Do not repaint or modify either asset. No additional figures, props, text, UI, or watermark.`

### 12.11. Quy tắc quản lý asset

- Chín background chính thức nằm trong `game/assets/images/backgrounds/`; sprite Thanh và người phụ nữ ở Cục nằm trong `characters/`. Phong cách đã chốt: flat vector hình khối, trường học Việt Nam cũ, không có người hay quái trong background. Các prompt ở 12.1–12.13 là bản cũ (phong cách vẽ tay, trường Nhật), chỉ để tham khảo.
- Khung thoại che khoảng 1/4 phía dưới, HUD che góc trên bên trái: không đặt chi tiết quan trọng ở đó. Ảnh khác tỷ lệ 16:9 sẽ bị cắt bớt mép.
- Background là layer riêng, không chứa ma nữ. Sprite ma là PNG alpha độc lập; hiện chưa dùng ở địa điểm nào.
- Không sử dụng sprite hoặc composite ma nữ ở các địa điểm khác.
- Giữ tỷ lệ 16:9 cho background; giữ nguyên thiết kế sprite sau khi được duyệt. Không tự đổi tóc, đồng phục, bảng màu, tỷ lệ cơ thể hoặc mức độ siêu nhiên giữa các lần tạo.
- Khi có công cụ tạo ảnh, tạo từng background riêng theo prompt, kiểm tra không có chữ/nhân vật ngoài ý muốn, sau đó mới tạo sprite và ghép layer. Không đánh dấu asset là chính thức trước khi người dùng duyệt thiết kế ma nữ.

### 12.12. Background — Đoạn mở đầu

**Asset:** `opening_prologue_bg.png`. Dùng cùng góc nhìn và bố cục với 12.2 để người chơi nhận ra căn phòng khi tỉnh dậy.
**Prompt:**
`16:9 widescreen anime visual novel background, the same empty old Japanese high-school classroom and the same camera angle as opening_classroom_bg.png, on an ordinary late afternoon after class, soft golden sunlight through large windows, orderly wooden desks, two chairs pulled up to one desk near the window, on that desk an aged yellow sheet of paper with a single long winding ink line and one old coin in the middle, chalkboard, working wall clock. Calm, warm, almost nostalgic, with only a faint sense that something is off. Leave uncluttered space in the lower foreground. No people, no silhouettes, no ghost, no readable text, no watermark, no UI.`

### 12.13. Background — Kết thúc

**Asset:** `opening_ending_bg.png`
**Prompt:**
`16:9 widescreen anime visual novel background, view from the street just outside an old school gate on an ordinary night, a quiet road with warm street lamps in the foreground, the rusted iron gate standing open, the school building completely dark behind it with every window black. Natural deep-blue night sky, no red light. Relief mixed with lingering unease, hand-painted, same school architecture as the companion locations. Leave clear space at one side for a character sprite. No people, no silhouettes, no ghost, no readable text, no watermark, no UI.`
