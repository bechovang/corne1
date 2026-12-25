# Hướng Dẫn Chi Tiết Bản Keymap Corne 42-Key (ZMK v0.3)
> **Tối ưu hóa cho:** Neovim + Tmux + Sway/Linux + Lập trình  
> **Kiến trúc:** 4 layer · Momentary L1/L2 thuần · L3 Lock + One-shot · Urob Timeless HRM  
> **Tương thích:** Nick Coutsos Keymap Editor & ZMK Studio

---

## 1. Triết Lý Thiết Kế

1. **Keyboard-centric, CLI-first, minimalism:** firmware đơn giản; shortcut riêng theo hệ điều hành xử lý qua dotfiles khi phù hợp.
2. **Urob's Timeless Home Row Mods (GACS bilateral):**
   * Thứ tự ngón: **GUI - Alt - Ctrl - Shift** từ út vào trỏ ở cả hai tay.
   * `require-prior-idle-ms = 150` + bilateral `hold-trigger-key-positions` + `hold-trigger-on-release` → gõ lướt cùng bên không bao giờ ra mod.
   * **Hai nhóm timing (V5 — phương án C):** **250ms GUI/Alt** cho A/S/L/; (`&hml`/`&hmr`) và **200ms Ctrl/Shift** cho D/F/J/K (`&hml_f`/`&hmr_f`). `quick-tap-ms = 175` cho gõ đúp ký tự.
   * Lưu ý: `balanced` có thể phân giải Hold sớm hơn khi bấm phím thứ hai; tapping-term thấp hơn tăng nguy cơ misfire — không cam kết 100% không nhận nhầm. Đo thực tế qua Timing Lab trong trainer.
   * 📐 Mở `docs/trainer.html` → 📊 Analytics để chỉnh theo số liệu gõ thật (đồ thị so với vạch 280ms, gợi ý RPIM cho combo K+L/L+;). Không tự tối ưu khi chưa có dữ liệu.
3. **Dedicated Momentary Layers:** thumb 36/37 là `&mo` thuần — 0ms trễ, không Tap Dance, không Hold-Tap, không Magic Caps.
4. **Chỉ 4 layer,** không external module, ZMK revision v0.3.

---

## 2. Chi Tiết Các Layer

### Layer 0 — QWERTY (Base)

```text
 Esc    Q     W     E     R     T   |   Y     U     I     O     P    Del
 EVKey  A/G  S/Alt D/Ctl F/Sft  G   |   H    J/Sft K/Ctl L/Alt ;/G    '
 Ditto  Z     X     C     V     B   |   N     M     ,!    .?    /   Menu

                  L1    L2    Tab  | Enter Space Repeat
```

* **HRM:** giữ = modifier, gõ nhanh = chữ. Custom Shift `Shift+,`=`!`, `Shift+.`=`?` qua `&mm_bang`/`&mm_question` (morph cả MOD_LSFT|MOD_RSFT nên HRM hai tay đều ăn).
* **Ditto** (24) = `Ctrl+'` (clipboard manager Windows). **EVKey** (12) = `Ctrl+Shift` đổi bộ gõ.
* **Menu** (35) = `&kp K_APP` — Application/Context Menu *keyboard* cho đối tượng đang focus/chọn (tùy ứng dụng; không phải mọi app Linux đều hỗ trợ).
* **Phân biệt Context Menu vs Right Click:**

| Chức năng | Context Menu | Right Click |
|---|---|---|
| Layer | L0 | L1 |
| Position | 35 | 35 |
| Loại HID | Keyboard | Mouse |
| Binding | `&kp K_APP` | `&mkp RCLK` |
| Đối tượng | Đối tượng đang focus/chọn | Vị trí con trỏ |
| Cần pointing support | Không | Có |

Sau khi flash, HID descriptor đổi → nếu BLE không nhận chuột phải thì remove & pair lại thiết bị trên host.
* **CapsWord** chỉ qua combo **F+J**.

### Layer 1 — NAV-EDIT-WM (giữ 36)

```text
 Esc   WinQ  WinW  WinE  WinR  WinT | Home  PgDn  PgUp  End   ScrT  Del
 EVKey GUI   Alt   Ctrl  Shift Tmux |  ←     ↓     ↑     →    ×Tab  +Tab
 Redo  Undo  Cut   Copy  Paste All  | Prev  Next  Sel←  Sel→ AltTab RClick

                  ▽     ▽    Tab   | Bksp  Space Enter
```

* **Super+Q/W/E/R/T** giữ nguyên (đã thảo luận Sway workspace numbering nhưng chưa quyết định — không tự đổi thành Super+1..5).
* **Tab management:** ×Tab = `Ctrl+W` (close), +Tab = `Ctrl+Shift+T` (reopen), Prev/Next = `Ctrl+PageUp/PageDown` (tốt cho cả browser lẫn Excel worksheet — không đổi thành Ctrl+Tab).
* **Screenshot** (10): custom hold-tap `ht_screenshot` (`hold-preferred`, `tapping-term-ms = 220` — giá trị khởi tạo để kiểm thử): **tap** = Print Screen, **hold** = GUI+Shift+S. Timing HRM không bị ảnh hưởng.
* **Hàng giữa trái = modifier thuần** để bấm kèm điều hướng không chờ tapping-term.
* **AltTab** (34): giữ Shift thuần (16) rồi bấm 34 = Alt+Shift+Tab. Không Smart Alt+Tab. **RClick** (35) = `&mkp RCLK`.
* **Thumb 39 = Backspace** trên L1 (L0/L2: 39 = Enter, Repeat đã dời ra 41).
* Undo (Ctrl+Z) tại 25, Redo (Ctrl+Y) tại 24, Select All tại 29, Select Word ←/→ tại 32/33.

### Layer 2 — SYMBOL (giữ 37)

```text
 Esc    !     @     #     $     %   |   ^     &     {     }     *    Del
 EVKey  _     ~     \     |     +   |   -     =     [     ]     :   L3Lock
 1shot  `     ;     <     >     "   |  <=    >=     (     )     ?     '

                  ▽     ▽    Tab   | Enter Space Repeat
```

* **L3Lock (23)** = `&tog 3`; **One-shot L3 (24)** = `&sl 3` (thay Undo cũ — Undo vẫn ở L1; release-after-ms mặc định ZMK v0.3 ~1000ms).
* **Macro `<=` (30) / `>=` (31):** `zmk,behavior-macro` `&macro_tap &kp LT &kp EQUAL` — 2 ký tự HID tuần tự, KHÔNG dùng Unicode ≤ ≥, không thêm macro `!=`/`==` hay cặp ngoặc tự đóng.
* Ngoặc `{}` `[]` `()` thẳng 3 cột dọc; `'` thuần tại 35 (không trans kế thừa RClick).
* **Quy trình L3Lock:** giữ 37 → tap 23 → nhả 37 → nhập số/toán tử liên tục → thoát bằng 23/36/40.
* **Quy trình One-shot:** giữ 37 → tap 24 → nhả → bấm 1 phím L3 → tự về Base.

### Layer 3 — NUM-FN-BT (NUM Lock hoặc One-shot)

```text
 F12    F1    F2    F3    F4    F5  |   +     7     8     9     *    Del
 Esc    F6    F7    F8    F9    F10 |   -     4     5     6     /   Unlock
 —      BT0   BT1   BT2   BT3   F11 |   %     1     2     3     =     .

                Cancel   0    Tab  | Bksp  Space* Enter
```

* **Numpad dịch phải 1 cột** (ergonomics: trỏ = 7/4/1/0, giữa = 8/5/2, áp út = 9/6/3, **% = thumb trái 37**). Dùng `N0–N9` (number row) — không phụ thuộc NumLock host.
* **Ba đường thoát L3 (đúng thiết kế):**
  1. **23 Unlock** = `&tog_off 3` (behavior `zmk,behavior-toggle-layer` + `toggle-mode = "off"` — chỉ tắt layer, không bao giờ khóa lại; an toàn cả khi L3 đang Lock lẫn One-shot vì tránh race quick-release của `&sl`).
  2. **36 Cancel** = `&to 0` — về Base, không gửi ký tự.
  3. **40 Space+Exit** = macro gửi đúng 1 Space rồi `&to 0`.
* Trong NUM Lock: Tab/Enter/Bksp/Del/Esc/F-key **không** tự thoát. One-shot NUM tự thoát theo semantics sticky layer ZMK.
* **Bluetooth:** BT_SEL 0–3 ở hàng dưới trái; **BT_CLR_ALL = combo Esc + F11** (12+29, chỉ Layer 3, timeout 400ms) — phím CLR đơn đã bỏ để chống xóa bond nhầm khi dùng One-shot L3. BT_CLR_ALL xóa bond trên TẤT CẢ profile của cả 2 nửa (khác BT_CLR cũ chỉ xóa profile active trên nửa central). **Bootloader = combo F12 + Del** (0+11, chỉ L3).

---

## 3. Cụm 6 phím ngón cái

| Layer | 36 | 37 | 38 | 39 | 40 | 41 |
|---|---|---|---|---|---|---|
| L0 | L1 (mo) | L2 (mo) | Tab | Enter | Space | Repeat |
| L1 | trans | trans | Tab | Backspace | Space | Enter |
| L2 | trans | trans | Tab | Enter | Space | Repeat |
| L3 | Cancel | 0 | Tab | Backspace | Space+Exit | Enter |

Giữ đồng thời 36+37 chỉ chồng layer theo thứ tự ZMK thông thường — **không** tự kích hoạt L3 (conditional tri-layer cũ đã bị xóa).

---

## 4. Combos

| Combo | Positions | Kết quả | Timeout | Prior idle | Scope |
|---|---|---|---|---|---|
| J+K | 19,20 | Esc | 18ms | 100ms | L0 |
| K+L | 20,21 | Backspace | 18ms | 100ms | L0 |
| L+; | 21,22 | Delete | 25ms | 100ms | L0 |
| H+K | 18,20 | `:` | 25ms | — | L0 |
| M+, | 31,32 | `-` | 18ms | — | L0 |
| C+V | 27,28 | Tab | 18ms | — | L0 |
| F+J | 16,19 | CapsWord | 35ms | — | L0 |
| Q+W | 1,2 | Ctrl+B | 25ms | — | L0 |
| 0+11 | 0,11 | Bootloader | 150ms | — | L3 |
| Esc+F11 | 12,29 | BT_CLR_ALL (xóa hết bond) | 400ms | — | L3 |

**V5 Aggressive + layer isolation:** toàn bộ 8 combo thường có `layers = <0>` — các xung đột cũ (J+K/K+L chặn số 45/56 trên NUM, C+V chặn Copy/Paste trên L1, F+J = Shift+Down trên L1, Q+W đè Super+Q/W) **đã được xử lý bằng scope L0**. **U+O (Ctrl+Backspace) đã xóa khỏi firmware** — thay bằng giữ 36 → Ctrl thuần (15) → Bksp (39). Bootloader giữ `layers = <3>`.

---

## 5. Workflow thực chiến

**Tmux — chọn window 3 bằng One-shot NUM:**
```text
Hold 36 + Tap G      (hoặc combo Q+W ngay Base) → Ctrl+B
Release 36
Hold 37 + Tap 24     → One-shot L3
Release 37
Tap 33               → số 3
```
Kết quả: `Ctrl+B 3`, tự về Base.

**Neovim count:** `3dd` = giữ 37 → tap 24 → nhả → tap 33 → nhả → gõ `dd` trên Base. Tương tự `5yy`, `2w`, `4gt`.

**Sway:** giữ 36 → GUI thuần + mũi tên (focus), GUI+Shift + mũi tên (di chuyển window).

**Linux compatibility notes:** Ctrl+C/Z trong terminal = interrupt/suspend · clipboard terminal = Ctrl+Shift+C/V · Ditto là Windows (Linux: copyq/gpaste) · EVKey shortcut cần ánh xạ bộ gõ Linux khi chuyển OS · Ctrl+W trong Neovim là window command · Alt+Tab/screenshot cần bind Sway.

---

## 6. Timing Lab & quy trình tinh chỉnh

Mở `docs/trainer.html` → **⏱ Timing Lab**:
- Quản lý timing profile (Original V4 · Current V5 đã flash · Urob Reference *tham khảo* · Experimental · Combo-only · HRM-only · Custom) — chọn profile chỉ mô tả cấu hình, không reprogram firmware.
- Combo Test (Isolated/After Typing/Repeated), Rolling & Telex Test, HRM Test đủ 8 phím (cross-hand, same-hand — bilateral có thể chặn same-hand), English Typing, Workflow.
- Advisor đề xuất theo bằng chứng (pass-rate/gap thật), đổi MỘT tham số mỗi lần thử, confidence low khi n<10.
- Export JSON/CSV/Markdown/ZMK timing config (tên node thật, "review before applying").
- ⚠️ Trainer chỉ đo host event timing — không suy luận được timeout/tapping-term thật từ 2 HID events; kết quả là xu hướng, không phải bằng chứng tuyệt đối.

## 7. Nạp Firmware

1. [nickcoutsos.github.io/keymap-editor](https://nickcoutsos.github.io/keymap-editor) — login GitHub, chọn repo, chỉnh đồ họa 4 layer; Save = commit + build tự động.
2. Hoặc push thủ công → GitHub Actions build artifact `corne_left_studio` / `corne_right_studio`.
3. Bootloader: bấm đúp RST vật lý, hoặc giữ L3 rồi combo **F12+Del** (0+11).
4. Copy `.uf2` vào ổ `NICENANO` từng nửa (chi tiết [ERGONOMICS.md](ERGONOMICS.md)).
5. **ZMK Studio:** nếu đã remap persistent, keymap trên thiết bị có thể đè layout sau flash — kiểm tra/reset trong Studio nếu cần.
