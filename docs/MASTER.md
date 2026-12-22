# GAME PROJECT – MASTER DOCUMENT
**Project:** Modular Visual Novel / Investigation Game  
**Document Type:** Game Design & Technical Handoff  
**Purpose:** Tổng hợp bối cảnh dự án, gameplay, kiến trúc, yêu cầu kỹ thuật và các quyết định đã thống nhất.

---

# 1. TỔNG QUAN DỰ ÁN

## 1.1. Định hướng

Dự án là một game Visual Novel có kết hợp gameplay (Hybrid Visual Novel).

Game không đơn thuần là một cuốn tiểu thuyết có hình ảnh và hội thoại. Người chơi cần trực tiếp tham gia vào quá trình chơi thông qua:

- Khám phá địa điểm.
- Tương tác với NPC.
- Kiểm tra và thu thập vật phẩm.
- Quản lý Inventory.
- Thu thập manh mối.
- Điều tra và giải quyết sự kiện.
- Thực hiện các bài kiểm tra chỉ số.
- Quản lý thời gian và tài nguyên.
- Chịu hậu quả từ các quyết định và hành động.

Ưu tiên trải nghiệm:
- Gameplay rõ ràng.
- Narrative-driven.
- Khám phá và điều tra.
- Có khả năng mở rộng thành nhiều kịch bản độc lập.
- UI trực quan, có thể tái sử dụng.
- Nội dung truyện được tách biệt khỏi hệ thống gameplay.

## 1.2. Triết lý thiết kế

1. Người chơi phải có cảm giác đang chơi một game thực sự, không chỉ đọc văn bản.
2. Gameplay và narrative cần kết hợp với nhau.
3. Các hệ thống gameplay phải có tính tái sử dụng.
4. Mỗi scenario có thể có cơ chế và nội dung riêng.
5. UI không được chứa logic gameplay phức tạp.
6. Không hardcode nội dung của một scenario vào Core Engine.
7. Hệ thống phải hỗ trợ Save/Load và Rollback của Ren'Py nếu tiếp tục sử dụng engine này.

## 1.3. Engine

Dự án trước đó được xây dựng theo hướng Ren'Py 8.x.

Tuy nhiên, trong các cuộc trao đổi gần đây, đã có thảo luận về việc chuyển sang engine khác để hỗ trợ vibe coding dễ dàng hơn, với GDevelop được đề cập.

**Trạng thái:** Chưa xác nhận chắc chắn việc chuyển engine. Không được tự ý giả định rằng dự án đã migrate hoàn toàn sang GDevelop hoặc tiếp tục bắt buộc sử dụng Ren'Py.

---

# 2. KIẾN TRÚC TỔNG THỂ

## 2.1. Mục tiêu kiến trúc

Xây dựng một framework Visual Novel có khả năng chạy nhiều scenario.

Mỗi scenario là một module nội dung độc lập, sử dụng lại các hệ thống chung.

Kiến trúc tổng quát:

Core Engine
→ Scenario Manager
→ Scenario Content
→ Shared Gameplay Systems

## 2.2. Cấu trúc thư mục định hướng

```text
game/
│
├── script.rpy
│
├── UI/
│   ├── components/
│   ├── styles/
│   └── layouts/
│
├── screens/
│   ├── location/
│   ├── NPC/
│   ├── monster/
│   ├── inventory/
│   ├── dialogue/
│   ├── investigation/
│   └── common/
│
├── systems/
│   ├── core/
│   ├── scenario/
│   ├── character/
│   ├── time/
│   ├── death/
│   ├── respawn/
│   ├── navigation/
│   ├── location/
│   ├── interaction/
│   ├── action/
│   ├── dialogue/
│   ├── inventory/
│   ├── investigation/
│   ├── event/
│   ├── stat_test/
│   └── card/
│
├── scenarios/
│   ├── scenario_001/
│   │   ├── config/
│   │   ├── data/
│   │   ├── scripts/
│   │   └── scenario.rpy
│   │
│   └── scenario_002/
│
└── assets/
    ├── images/
    ├── audio/
    ├── fonts/
    └── animations/
```

Đây là cấu trúc định hướng. Khi triển khai phải kiểm tra kiến trúc thực tế, không tạo hàng loạt file rỗng hoặc di chuyển code không cần thiết.

### Quy tắc phân chia

**UI/**
- Component dùng lại.
- Style.
- Layout.
- Các thành phần giao diện chung.

**screens/**
- Ren'Py Screens.
- Location Screen.
- NPC Interaction Screen.
- Monster Screen.
- Inventory Screen.
- Dialogue Screen.
- Investigation Screen.

**systems/**
- Gameplay logic.
- State management.
- Các manager.
- Xử lý điều kiện và kết quả.

**scenarios/**
- Nội dung riêng của từng scenario.
- Location data.
- NPC data.
- Event data.
- Action data.
- Dialogue.
- Scenario-specific configuration.

**assets/**
- Toàn bộ hình ảnh, âm thanh, font và animation.

Tất cả asset phải được đọc từ `game/assets/`.

Không tự tạo hoặc tải asset khi chưa được yêu cầu. Trong giai đoạn đầu sử dụng placeholder an toàn.

---

# 3. SCENARIO ARCHITECTURE

## 3.1. Scenario Manager

Scenario Manager chịu trách nhiệm:

- Đăng ký scenario.
- Khởi tạo scenario.
- Kết thúc scenario.
- Restart scenario.
- Theo dõi scenario hiện tại.
- Reset state của scenario.
- Quản lý trạng thái hoạt động.

Mỗi scenario có một ID riêng.

## 3.2. Scenario độc lập

Mỗi scenario cần có:

- Scenario ID.
- Scenario configuration.
- Initial location.
- Character initial stats.
- Initial HP.
- Initial inventory.
- Maximum rounds.
- Location data.
- NPC data.
- Action data.
- Event data.
- Dialogue data.

Không được hardcode những giá trị này vào Core Engine.

## 3.3. Mở rộng scenario

Để tạo scenario mới, mục tiêu là chỉ cần:

1. Tạo module scenario.
2. Tạo configuration.
3. Tạo dữ liệu gameplay.
4. Tạo nội dung và script.
5. Đăng ký scenario.

Không phải viết lại toàn bộ Core Engine.

---

# 4. CHARACTER SYSTEM

## 4.1. Các chỉ số nhân vật

Nhân vật có ba chỉ số chính:

| ID | Tên | Ý nghĩa |
|---|---|---|
| knowledge | Knowledge | Kiến thức |
| strength | Strength | Sức mạnh |
| willpower | Willpower | Ý chí |

HP được quản lý riêng, không phải một trong ba chỉ số chính.

## 4.2. HUD

HUD hiển thị:

- HP Bar.
- Knowledge – biểu tượng quyển sách.
- Strength – biểu tượng nắm đấm.
- Willpower – biểu tượng đầu/brain.
- Các giá trị được cập nhật động.

Ba chỉ số phải nằm ngay bên dưới HP Bar.

Không hardcode giá trị trực tiếp trong UI.

## 4.3. Character Stats Manager

Các API định hướng:

```python
get_stat(stat_id)
set_stat(stat_id, value)
increase_stat(stat_id, amount)
decrease_stat(stat_id, amount)
get_all_stats()
```

Cần phân biệt:

- Base Stats.
- Passive Bonuses.
- Effective Stats.

Effective Stat = Base Stat + Passive Bonuses.

Không ghi đè Base Stats khi áp dụng bonus từ vật phẩm.

---

# 5. LOCATION & NAVIGATION SYSTEM

## 5.1. Location Manager

Quản lý:

- Location hiện tại.
- Danh sách Location.
- Chuyển đổi giữa các Location.
- Location background.
- Trạng thái của Location.
- Các Action khả dụng tại Location.

## 5.2. Navigation

Người chơi có thể di chuyển giữa các Location thông qua hệ thống Navigation.

Location phải được định nghĩa bằng data riêng, không viết cứng trong UI.

## 5.3. Location Screen

Location Screen hiển thị:

- Background.
- Tên Location.
- Các đối tượng tương tác.
- NPC.
- Các Action khả dụng.
- Navigation options.

---

# 6. ACTION SYSTEM

## 6.1. Nguyên tắc

Action là danh sách hành động động theo từng Location.

Không sử dụng một danh sách Action cố định cho toàn bộ game.

Location chỉ lưu Action ID.

Định nghĩa Action nằm trong hệ thống Action Data riêng.

## 6.2. Action Manager

Trách nhiệm:

- Đọc Action ID.
- Tìm Action Definition.
- Kiểm tra điều kiện.
- Kiểm tra trạng thái khả dụng.
- Thực thi Action.
- Cập nhật trạng thái sau khi thực hiện.

Action List Screen lấy dữ liệu từ Action Manager.

## 6.3. Các loại Action

Các loại đã đề cập:

- examine
- npc
- item
- pickup
- event
- custom

Không đưa End Game hoặc End Scenario vào danh sách Action thông thường.

Scenario Manager vẫn có quyền kết thúc scenario khi cần thiết.

## 6.4. Action động theo Location

Ví dụ:

Location A:
- Examine Desk.
- Talk to NPC.
- Pick up Pen.

Location B:
- Examine Door.
- Examine Window.
- Trigger Event.

Khi đổi Location, Action List phải được cập nhật theo Location mới.

Action ID không hợp lệ phải được xử lý an toàn.

Nếu không có Action, hiển thị Empty State.

---

# 7. INTERACTION FLOW

## 7.1. Quy tắc chung

Sau khi một Action hoặc Event hoàn thành, người chơi quay lại Location ban đầu.

Không để từng hệ thống tự viết logic quay về Location riêng biệt.

## 7.2. Centralized Interaction Completion

Định hướng:

```text
begin_interaction()
complete_interaction()
```

Khi bắt đầu:
- Lưu originating Location.
- Lưu interaction ID.
- Lưu trạng thái hiện tại.
- Bắt đầu sequence.

Khi hoàn thành:
- Xóa temporary interaction state.
- Trả người chơi về originating Location.

Áp dụng cho:

- Examine.
- NPC Interaction.
- Pickup.
- Use Item.
- Event.
- Stat Test.
- Custom Action.

## 7.3. Ngoại lệ

Không tự động quay về Location khi:

- Interaction chưa hoàn thành.
- Dialogue sequence còn tiếp tục.
- Người chơi đang lựa chọn.
- Stat Test đang chờ kết quả.
- Event có nhiều bước.
- Có yêu cầu chuyển Location rõ ràng.
- Game Over hoặc terminal flow đang hoạt động.

Phải hỗ trợ Save/Load/Rollback trong lúc interaction đang diễn ra.

---

# 8. NPC INTERACTION SYSTEM

## 8.1. NPC Interaction Screen

Khi click NPC, mở một màn hình tương tác riêng.

Giao diện:

- NPC Illustration ở phía trên.
- NPC Name.
- Danh sách Interaction Options.

Ví dụ NPC thử nghiệm:

- Classmate A.
- Option: "What's wrong with you?"
- Option: Close.

Đây là dữ liệu placeholder, không phải nội dung cốt truyện bắt buộc.

## 8.2. Talk Flow

```text
Location
   ↓
NPC Interaction Screen
   ↓
Select Talk
   ↓
Dialogue Response
   ↓
Continue
   ↓
Return to Location
```

Close phải quay lại Location ngay lập tức.

## 8.3. Tái sử dụng

Chỉ xây dựng một NPC Interaction Screen dùng chung.

Screen nhận `npc_id` và tải:

- Name.
- Image.
- Options.
- Dialogue data.

Không tạo một Screen riêng cho mỗi NPC.

Dialogue Data tách khỏi UI.

---

# 9. INVENTORY & ITEM SYSTEM

## 9.1. Pickup

Người chơi có thể nhặt vật phẩm tại Location.

Ví dụ:
- Pen.

Khi thực hiện Pickup:
1. Kiểm tra vật phẩm hợp lệ.
2. Kiểm tra điều kiện nhặt.
3. Thêm vật phẩm vào Inventory.
4. Áp dụng passive effect nếu có.
5. Cập nhật trạng thái Pickup Action.
6. Quay về Location thông qua Interaction Completion.

## 9.2. Item Data

Mỗi Item có các thông tin:

```python
{
    "id": "pen",
    "name": "Pen",
    "description": {},
    "image": None,
    "item_type": "passive",
    "effects": [
        {
            "type": "stat_bonus",
            "stat": "knowledge",
            "value": 1
        }
    ],
    "stackable": False,
    "max_stack": 1
}
```

Ví dụ trên chỉ là cấu trúc minh họa.

## 9.3. Passive Item

Ví dụ Pen:

- Nhặt được Pen.
- Knowledge tăng thêm 1.
- Khi Pen không còn trong Inventory, bonus phải được loại bỏ.
- Không cộng bonus nhiều lần khi mở Inventory hoặc load save.

Effective Knowledge = Base Knowledge + Passive Bonus.

Chưa yêu cầu xây dựng Equipment System riêng.

## 9.4. Inventory Manager

API định hướng:

```python
add_item(item_id, quantity)
remove_item(item_id, quantity)
has_item(item_id)
get_item_quantity(item_id)
get_inventory_items()
get_item_data(item_id)
```

## 9.5. Inventory Screen

Hiển thị:

- Danh sách Item.
- Icon hoặc Image.
- Name.
- Quantity.

Click vào Item mở Item Detail.

## 9.6. Item Detail

Hiển thị:

- Item Image.
- Item Name.
- Description.
- Item Type.
- Effects.
- Quantity.

Close quay về Inventory Screen, không quay về Location.

## 9.7. Item Types tương lai

Có thể mở rộng:

- Passive.
- Consumable.
- Quest.
- Key Item.
- Equipment.

Giai đoạn hiện tại chỉ cần:
- Pickup.
- Storage.
- Item Detail.
- Passive Stat Bonus.

Không tự triển khai Consumable hoặc Equipment nếu chưa được yêu cầu.

---

# 10. STAT TEST SYSTEM

## 10.1. Ba loại Test

| Test | Sử dụng Stat |
|---|---|
| Knowledge Test | Knowledge |
| Strength Test | Strength |
| Willpower Test | Willpower |

Mỗi Test có:

- Test ID.
- Stat Type.
- Difficulty.
- Success Outcome.
- Failure Outcome.

## 10.2. Test Manager

Test Manager thực hiện:

1. Validate Test.
2. Lấy Character Stat.
3. Draw Card.
4. Resolve Card Effects.
5. Tính kết quả.
6. Trả structured result cho Scenario.

Scenario chịu trách nhiệm xử lý narrative và consequence.

---

# 11. RANDOM CARD POOL SYSTEM

## 11.1. Cơ chế

Mỗi Stat Test sẽ random một hoặc nhiều Card từ Random Card Pool.

Không sử dụng Draw Pile hoặc Discard Pile.

Mỗi lần Test là một lần random độc lập.

Card không bị loại khỏi Pool sau khi được rút.

Một Card có thể xuất hiện liên tiếp trong nhiều lần Test.

## 11.2. Initial Card Pool

| Card | Quantity | Probability |
|---|---:|---:|
| Modifier 0 | 2 | 25% |
| Modifier +1 | 2 | 25% |
| Modifier -1 | 2 | 25% |
| Auto Success | 1 | 12.5% |
| Auto Failure | 1 | 12.5% |
| Total | 8 | 100% |

Quantity quyết định xác suất xuất hiện.

Có thể thêm hoặc xóa Card Quantity để điều chỉnh xác suất.

## 11.3. Card Effects

Các effect ban đầu:

- test_modifier
- hp_change
- auto_success
- auto_failure
- draw_again

Ví dụ:

```python
{
    "id": "blood_price",
    "name": "Blood Price",
    "effects": [
        {
            "type": "test_modifier",
            "value": -3
        },
        {
            "type": "hp_change",
            "value": -1
        }
    ]
}
```

Một Card có thể có nhiều Effect.

Effect được xử lý theo thứ tự khai báo.

## 11.4. Draw Again

- Cho phép rút thêm Card.
- Card đã rút vẫn nằm trong Pool.
- Có thể rút trúng chính Card vừa xuất hiện.
- Giới hạn tối đa 3 lần rút bổ sung trong một Test để tránh vòng lặp vô hạn.

## 11.5. Effect Resolution

Quy trình:

1. Validate Test.
2. Lấy Base Stat.
3. Draw Card.
4. Process Effects.
5. Nếu có Draw Again, thêm lượt rút vào queue.
6. Cộng dồn Modifier.
7. Áp dụng HP Change.
8. Kiểm tra Auto Success/Failure.
9. Tính Final Score.
10. Trả kết quả.

Final Score:

Character Stat + Total Modifier

Nếu không có Auto Success hoặc Auto Failure:

- Final Score >= Difficulty: Success.
- Final Score < Difficulty: Failure.

Special precedence:

1. Nếu có Auto Failure: kết quả Failure.
2. Nếu không có Auto Failure nhưng có Auto Success: kết quả Success.
3. Nếu không có cả hai: so sánh Final Score và Difficulty.

## 11.6. Structured Result

Test Manager nên trả về:

- test_id
- stat_type
- stat_value
- difficulty
- drawn_cards
- effects
- total_modifier
- final_score
- hp_changes
- result
- success
- error / draw-limit information

Random chỉ được thực hiện khi gọi Test Manager, tuyệt đối không random trong quá trình Screen render.

---

# 12. TIME LIMIT SYSTEM

## 12.1. Mục tiêu

Game có giới hạn thời gian theo Round.

Mặc định:
- Maximum Rounds: 30.
- Remaining Rounds: 30.

Khi hết thời gian, nhân vật chết.

Time Limit phải được cấu hình riêng theo Scenario.

Không hardcode 30 trong Time Manager.

## 12.2. Time Manager

Trách nhiệm:

- Lưu Maximum Rounds.
- Lưu Remaining Rounds.
- Advance Round.
- Kiểm tra Time Expired.
- Reset Timer khi Respawn.

API định hướng:

```python
get_remaining_rounds()
get_max_rounds()
advance_round()
reset_time()
is_time_expired()
```

## 12.3. HUD

Hiển thị:
- Remaining Rounds.
- Maximum Rounds.

Ví dụ:

30 / 30

Sau mỗi Round hợp lệ, số Remaining Rounds giảm 1.

**Quy tắc trừ Round cụ thể vẫn cần được xác nhận:** Trừ sau mỗi Action hay chỉ sau những Action được đánh dấu tiêu tốn thời gian.

Không được tự ý trừ thời gian khi:
- Screen refresh.
- Dialogue hiển thị.
- Người chơi chỉ đọc thông tin.
- UI mở hoặc đóng.

---

# 13. DEATH & RESPAWN SYSTEM

## 13.1. Death Conditions

Nhân vật chết khi:

1. HP <= 0.
2. Remaining Rounds <= 0.

Cả hai điều kiện đều phải được xử lý thông qua một Death Manager tập trung.

## 13.2. Death Count

Nhân vật có thêm một chỉ số:

`death_count`

Mỗi lần chết:
- death_count += 1.

Death Count là dữ liệu persistent duy nhất được giữ lại qua các lần Respawn.

## 13.3. Respawn Behavior

Sau khi chết, nhân vật quay về trạng thái ban đầu của Scenario.

Reset:

- HP.
- Base Character Stats.
- Passive Bonuses.
- Effective Stats.
- Remaining Rounds.
- Current Location.
- Inventory.
- Location States.
- NPC States.
- Event States.
- Action Availability.
- Action Completion States.
- Investigation Progress.
- Collected Clues.
- Scenario-specific Temporary Variables.
- Active Interaction.
- Dialogue State.
- Temporary UI State.

Không reset:

- Death Count.

## 13.4. Respawn Flow

```text
Player performs action
        |
        v
Update gameplay state
        |
        v
Check death conditions
        |
        +----------------------+
        |                      |
       HP <= 0          Remaining <= 0
        |                      |
        +----------+-----------+
                   |
                   v
              Trigger Death
                   |
                   v
             Death Count +1
                   |
                   v
              Death Screen
                   |
                   v
            Player confirms
                   |
                   v
           Reset gameplay state
                   |
                   v
          Restore initial location
                   |
                   v
          Restore initial HP/stats
                   |
                   v
           Restore initial inventory
                   |
                   v
             Reset timer to 30
                   |
                   v
                Respawn
```

## 13.5. Death Screen

Hiển thị:
- Death notification.
- Death reason.
- Current Death Count.
- Respawn button.

Death UI phải tái sử dụng được giữa các Scenario.

Không hardcode narrative riêng vào Death Screen.

## 13.6. Reset Strategy

Không reset toàn bộ Ren'Py store một cách tùy tiện.

Phải phân biệt:

- Framework Configuration.
- Scenario Registration.
- Persistent Data.
- Character Gameplay State.
- Scenario Gameplay State.
- Temporary Interaction State.

Chỉ reset gameplay state.

Death Count phải nằm ngoài nhóm state bị reset.

---

# 14. GAME STATE & SAVE/LOAD

Tất cả hệ thống cần tương thích với Save/Load.

Các trạng thái cần được lưu:

- Character HP.
- Character Stats.
- Passive Bonuses.
- Inventory.
- Current Location.
- Location States.
- NPC States.
- Event States.
- Action States.
- Investigation Progress.
- Time State.
- Death Count.
- Active Interaction.
- Respawn State.

Đối với Ren'Py:

- Ưu tiên Ren'Py-managed `default` variables cho mutable gameplay state.
- Không sử dụng mutable global state không được quản lý.
- Tránh side effects trong Screen render.
- Random chỉ chạy trong explicit gameplay calls.
- Phải kiểm tra Rollback để tránh duplicate effects.

---

# 15. UI REQUIREMENTS

Các Screen chính:

1. Main Gameplay / Location Screen.
2. Character HUD.
3. NPC Interaction Screen.
4. Dialogue Screen.
5. Action List Screen.
6. Inventory Screen.
7. Item Detail Screen.
8. Stat Test Screen.
9. Event Screen.
10. Death Screen.
11. Respawn Flow.

UI phải:
- Có tính tái sử dụng.
- Không chứa business logic.
- Đọc dữ liệu từ Manager.
- Cập nhật theo gameplay state.
- Sử dụng placeholder nếu chưa có asset.

---

# 16. CODE & IMPLEMENTATION RULES

1. Inspect existing architecture before modifying.
2. Reuse existing Managers and Systems.
3. Avoid duplicate state.
4. Do not rebuild unrelated systems.
5. Separate UI, Systems, and Scenario Content.
6. Do not hardcode scenario-specific data into Core.
7. Use data-driven architecture where appropriate.
8. Handle invalid IDs safely.
9. Keep Save/Load/Rollback compatibility.
10. Do not execute gameplay effects during Screen rendering.
11. Implement incrementally.
12. Report modified files and integration points after each phase.
13. Do not create unnecessary empty files.
14. Use placeholder assets until actual assets are supplied.
15. Missing assets must not crash the game.

For Ren'Py-specific conventions:
- Avoid generated labels such as `_call_spend_time_xx`.
- Prefer explicit function calls such as `spend_time(1)`.
- Split localization strings.
- For long descriptions, use a nested `description` object with numbered keys where applicable.

---

# 17. TESTING REQUIREMENTS

## Character
- Stats load correctly.
- Passive bonuses apply correctly.
- Effective Stats update correctly.

## Location & Action
- Action list changes by Location.
- Invalid Action IDs are safe.
- Action availability updates correctly.

## NPC
- NPC screen loads correct data.
- Talk opens dialogue.
- Continue returns to Location.
- Close returns immediately.

## Inventory
- Pickup adds item.
- Duplicate pickup is handled correctly.
- Item Detail displays correct data.
- Passive bonuses are not duplicated.
- Removing item removes passive bonus.

## Stat Test
- Correct stat is used.
- Card probabilities match configured quantities.
- Same Card can be drawn consecutively.
- Multiple effects resolve in order.
- Draw Again respects its limit.
- Auto Success/Failure precedence works.
- HP effects are applied exactly once.

## Time / Death / Respawn
- Scenario starts with configured rounds.
- Valid round advancement reduces time exactly once.
- Non-time-consuming actions do not reduce time.
- HP reaching zero triggers death.
- Timer reaching zero triggers death.
- Simultaneous death conditions only count as one death.
- Death Count increments correctly.
- All gameplay progress resets after respawn.
- Initial Location is restored.
- Initial Inventory and stats are restored.
- Timer resets.
- Death Count remains unchanged by reset.
- Multiple deaths work correctly.
- Save/Load/Rollback remain consistent.

---

# 18. CÁC QUYẾT ĐỊNH CHƯA ĐƯỢC CHỐT

Không được tự ý quyết định những nội dung sau khi triển khai.

1. Engine cuối cùng: Ren'Py hay GDevelop.
2. Round được trừ sau mỗi Action hay chỉ Action tiêu tốn thời gian.
3. Respawn có cần màn hình chờ/animation hay chỉ chuyển thẳng về Location ban đầu.
4. Death Count hiển thị trực tiếp trên HUD hay trong Character Information.
5. Có cần lưu thống kê tổng số lần chết giữa nhiều Scenario hay không.
6. Có cho phép Scenario tùy chỉnh toàn bộ Initial State hay chỉ một số thuộc tính.
7. Các Action nào được miễn phí và Action nào tiêu tốn thời gian.

---

# 19. DEVELOPMENT PRIORITIES

Đề xuất thứ tự triển khai:

**Phase 0 – Foundation**
- Kiểm tra Engine.
- Kiểm tra project structure.
- Kiểm tra state management.
- Kiểm tra load order và dependencies.

**Phase 1 – Core Architecture**
- Scenario Manager.
- Game State.
- Character Manager.
- Location Manager.
- Navigation.

**Phase 2 – Interaction**
- Action Manager.
- Interaction Completion.
- NPC Interaction.
- Dialogue.

**Phase 3 – Inventory**
- Item Data.
- Inventory Manager.
- Pickup.
- Item Detail.
- Passive Effects.

**Phase 4 – Gameplay**
- Stat Test.
- Random Card Pool.
- Card Effect Resolver.
- Event System.

**Phase 5 – Time & Survival**
- Time Manager.
- Death Manager.
- Respawn Manager.
- Death Screen.
- HUD Integration.

**Phase 6 – Scenario Content**
- Tạo scenario đầu tiên.
- Tích hợp location, NPC, actions, items, events.
- Kiểm thử toàn bộ gameplay loop.

**Phase 7 – QA**
- Save/Load.
- Rollback.
- Reset.
- Duplicate effects.
- Edge cases.
- Regression testing.

**Phase 8 – Second Scenario**
- Tạo scenario mới để xác nhận framework thực sự tái sử dụng được.

---

# 20. NGUYÊN TẮC LÀM VIỆC VỚI AI CODING AGENT

AI Coding Agent không được tự ý:
- Viết thêm cốt truyện.
- Tạo nhân vật mới.
- Tạo dialogue không được yêu cầu.
- Thay đổi gameplay đã thống nhất.
- Thay đổi kiến trúc tổng thể mà không giải thích.
- Xây dựng hệ thống trùng lặp.
- Tạo asset khi chưa được yêu cầu.

Khi nhận một task:
1. Đọc code hiện tại.
2. Xác định hệ thống liên quan.
3. Đưa ra implementation plan.
4. Chỉ sửa những phần cần thiết.
5. Kiểm tra integration.
6. Kiểm thử các trường hợp chính.
7. Báo cáo file đã thay đổi và các vấn đề còn tồn tại.

Người dùng là người quyết định thiết kế game và nội dung truyện. AI đóng vai trò technical partner, hỗ trợ kiến trúc, implementation, debugging và QA.