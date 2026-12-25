# Corne Keyboard ZMK Firmware & Monkeytype Visualizer

Repository cấu hình firmware **ZMK (v0.3)** cho bàn phím cơ công thái học **Corne (crkbd - 42 phím)** sử dụng vi điều khiển **nice!nano v2**, tích hợp sẵn công cụ giả lập & hiển thị bàn phím trực tiếp trên [Monkeytype.com](https://monkeytype.com).

---

## 📑 Mục lục
1. [Cấu trúc thư mục](#cấu-trúc-thư-mục)
2. [Kiến trúc 4 Layer](#kiến-trúc-4-layer)
3. [Cụm 6 phím ngón cái](#cụm-6-phím-ngón-cái)
4. [Home Row Mods hai nhóm timing](#home-row-mods-hai-nhóm-timing)
5. [L3: NUM Lock & One-shot NUM](#l3-num-lock--one-shot-num)
6. [Combos & Custom Shift](#combos--custom-shift)
7. [Tính năng đặc biệt](#tính-năng-đặc-biệt)
8. [Sử dụng với Linux/Sway/Tmux/Neovim](#sử-dụng-với-linuxswaytmuxneovim)
9. [Build & Flash firmware](#build--flash-firmware)
10. [Bluetooth re-pair](#bluetooth-re-pair)
11. [Trainer & Monkeytype Visualizer](#trainer--monkeytype-visualizer)

---

## 📁 Cấu trúc thư mục

```text
corne1/
├── .github/workflows/build.yml     # Workflow tự động build firmware ZMK bằng GitHub Actions
├── build.yaml                      # Ma trận nice_nano_v2 + shields corne_left / corne_right
├── config/
│   ├── corne.conf                  # Cấu hình ZMK (BLE, OLED, Sleep, ZMK_POINTING, RGB off...)
│   ├── corne.keymap                # Keymap 4 layer + HRM + combos + macro (nguồn chính)
│   ├── corne.overlay / corne.dtsi  # Cấu hình phần cứng DeviceTree (GPIO, Matrix, OLED)
│   ├── corne_via_layout.json       # VIA-style backup (approximation, xem ghi chú trong file)
│   └── west.yml                    # West manifest (ZMK revision v0.3)
├── split-keyboard-for-monkeytype/  # Chrome Extension hiển thị Corne 42 phím trên Monkeytype
│   ├── manifest.json
│   ├── halcyon-monkeytype.js       # Script nhúng sẵn layout (DEMO_DATA) 4 layer
│   └── icons/
├── docs/
│   ├── KEYMAP_GUIDE.md             # Hướng dẫn chi tiết keymap 4 layer
│   ├── ERGONOMICS.md               # Ergonomics + workflow nạp firmware
│   ├── layout_cheatsheet.html      # Cheat sheet in A4: 4 layer + combos + HRM
│   └── trainer.html                # Web luyện gõ: 12 chế độ + Học trình + ∞ Endless + Analytics
├── make_corne_data.py              # Sinh corne_standalone_data.json + corne_via_layout.json
└── patch_extension.py              # Cập nhật DEMO_DATA vào extension
```

---

## 🧠 Kiến trúc 4 Layer

### Layer 0 — QWERTY (Base)

```text
 Esc    Q     W     E     R     T   |   Y     U     I     O     P    Del
 EVKey  A    S     D     F     G   |   H     J     K     L     ;     '
 Ditto  Z     X     C     V     B   |   N     M     ,     .     /   Menu

                  L1    L2   Tab   | Enter Space Repeat
```

- **Home Row Mods** (giữ = modifier, gõ nhanh = chữ): `A`=GUI `S`=Alt `D`=Ctrl `F`=Shift · `J`=Shift `K`=Ctrl `L`=Alt `;`=GUI.
- **Custom Shift (mod-morph):** `Shift + ,` = `!` · `Shift + .` = `?` (cả Shift trái và phải qua HRM đều ăn).
- **Ditto** (24): `Ctrl+'` mở clipboard manager. **EVKey** (12): `Ctrl+Shift` đổi bộ gõ.
- **Menu** (35): `&kp K_APP` — Application/Context Menu *keyboard* (menu của đối tượng đang focus, tùy ứng dụng hỗ trợ — không phải mọi app Linux đều xử lý). Chuột phải thật vẫn ở **L1 position 35** (`&mkp RCLK`).
- Thumb 36/37 là **momentary thuần** (`&mo 1` / `&mo 2`) — 0ms trễ, không tap action, không hold-tap.

### Layer 1 — NAV-EDIT-WM (giữ 36)

```text
 Esc   WinQ  WinW  WinE  WinR  WinT | Home  PgDn  PgUp  End  ⇧PrtSc Del
 EVKey GUI   Alt   Ctrl  Shift Tmux |  ←     ↓     ↑     →   ×Tab +Tab
 Redo  Undo  Cut   Copy  Paste All  | Prev  Next  Sel←  Sel→ AltTab RClick

                  ▽     ▽    Tab   | Bksp  Space Enter
```

- `Win+Q/W/E/R/T` giữ nguyên cho window manager (Sway) — người dùng tự cấu hình số workspace nếu muốn.
- Tab management: `×Tab`=Ctrl+W · `+Tab`=Ctrl+Shift+T · `Prev/Next`=Ctrl+PageUp/PageDown (tương thích cả Excel worksheet).
- `⇧PrtSc` (10): **Tap** = Print Screen, **Hold** = GUI+Shift+S (screenshot).
- `Sel←/Sel→` = Ctrl+Shift+←/→ (chọn theo từ) · `All` = Ctrl+A · `AltTab` (34) — muốn Alt+Shift+Tab thì giữ Shift thuần (16) rồi bấm 34.
- Tmux prefix `Ctrl+B` tại 17, và combo `Q+W` ngay trên Base.

### Layer 2 — SYMBOL (giữ 37)

```text
 Esc    !     @     #     $     %   |   ^     &     {     }     *    Del
 EVKey  _     ~     \     |     +   |   -     =     [     ]     :   L3Lock
 1shot  `     ;     <     >     "   |  <=    >=     (     )     ?     '

                  ▽     ▽    Tab   | Enter Space Repeat
```

- **L3Lock** (23): `&tog 3` — khóa L3 để nhập số liên tục.
- **One-shot L3** (24): `&sl 3` — layer dính cho **một** phím tiếp theo (thay cho Undo cũ; Undo vẫn ở L1).
- **Macro `<=` / `>=`** (30/31): 1 phím gửi 2 ký tự HID (`<` rồi `=`), không dùng Unicode ≤ ≥.
- Ngoặc `{}` `[]` `()` thẳng cột dọc; `'` thuần tại 35 (không trans kế thừa RClick).

### Layer 3 — NUM-FN-BT (qua L3Lock / One-shot)

```text
 F12    F1    F2    F3    F4    F5  |   +     7     8     9     *    Del
 Esc    F6    F7    F8    F9    F10 |   -     4     5     6     /   Unlock
 BTCLR  BT0   BT1   BT2   BT3   F11 |   0     1     2     3     =     .

                Cancel   %    Tab  | Bksp  Space* Enter
```

- Numpad **dịch phải 1 cột**: trỏ phải = 7/4/1/0, giữa = 8/5/2, áp út = 9/6/3, **% = thumb trái (37)**.
- Dùng keycode `N0–N9` (số hàng trên) — không phụ thuộc NumLock của host.
- Bootloader = combo **F12 + Del** (vị trí vật lý 0+11), chỉ ăn ở Layer 3.

---

## 🦷 Cụm 6 phím ngón cái

| Layer | 36 | 37 | 38 | 39 | 40 | 41 |
|---|---|---|---|---|---|---|
| L0 | **L1** (mo) | **L2** (mo) | Tab | Enter | Space | Repeat |
| L1 | trans | trans | Tab | Backspace | Space | Enter |
| L2 | trans | trans | Tab | Enter | Space | Repeat |
| L3 | **Cancel** (→L0) | **0** | Tab | Backspace | **Space+Exit** | Enter |

- 36/37 = momentary thuần, không Tap Dance/Hold-Tap/Magic Caps.
- Khi giữ cả 36+37: chỉ chồng layer thông thường ZMK, **không** tự bật L3 (tri-layer cũ đã xóa).
- `Repeat` (`&key_repeat`, thumb 41) lặp phím/kết hợp vừa bấm — hữu dụng cho `ll`, `==`, chuỗi edit.

---

## 🏠 Home Row Mods hai nhóm timing

Urob Timeless HRM bilateral, flavor balanced, `require-prior-idle-ms = 150`, `quick-tap-ms = 175`, `hold-trigger-on-release`:

| Nhóm | Phím | Mod | tapping-term | Behavior |
|---|---|---|---|---|
| Chuẩn | A S L ; | GUI/Alt | **250ms** | `&hml` / `&hmr` |
| Nhanh | D F J K | Ctrl/Shift | **200ms** | `&hml_f` / `&hmr_f` |

⚠️ 200/250ms là giá trị thử nghiệm mục tiêu (phương án C): `balanced` có thể phân giải Hold sớm hơn trong điều kiện thuận lợi, nhưng tapping-term thấp hơn cũng tăng nguy cơ misfire — không cam kết 100% không nhận nhầm.

Hold-trigger chéo tay (bilateral): mod trái chỉ ăn khi gõ phím nửa phải hoặc thumb, và ngược lại.

---

## 🔐 L3: NUM Lock & One-shot NUM

```text
L0 --Hold 36--> L1 --Release--> L0
L0 --Hold 37--> L2 --Release--> L0
                 |--Tap 23--> L3 LOCK   (thoát: 23 Unlock · 36 Cancel · 40 Space+Exit)
                 |--Tap 24--> L3 ONE-SHOT (1 phím tiếp theo hoặc timeout → về L0)
```

- **Unlock** (L3 vị trí 23) dùng behavior `tog_off` (`toggle-mode = "off"`) — **chỉ tắt**, không bao giờ khóa lại L3 khi Sticky Layer vừa quick-release (an toàn ở cả 2 chế độ).
- **Cancel** (36): `&to 0`, không gửi ký tự.
- **Space+Exit** (40): macro gửi đúng 1 Space rồi `&to 0`.
- Trong NUM Lock: Tab/Enter/Bksp/Del/Esc/F-key **không** tự thoát.
- One-shot dùng `&sl 3` mặc định ZMK v0.3 (release-after-ms 1000ms).

---

## 🎹 Combos & Custom Shift

| Combo | Positions | Kết quả | Timeout | Prior idle | Scope |
|---|---|---|---|---|---|
| J+K | 19,20 | Esc | **18ms** | 100ms | L0 |
| K+L | 20,21 | Backspace | **18ms** | 100ms | L0 |
| L+; | 21,22 | Delete | **25ms** | 100ms | L0 |
| H+K | 18,20 | `:` | **25ms** | — | L0 |
| M+, | 31,32 | `-` | **18ms** | — | L0 |
| C+V | 27,28 | Tab | **18ms** | — | L0 |
| F+J | 16,19 | **CapsWord** | **35ms** | — | L0 |
| Q+W | 1,2 | Ctrl+B (Tmux) | **25ms** | — | L0 |
| 0+11 | 0,11 | **Bootloader** | 150ms | — | L3 (F12+Del) |
| Esc+F11 | 12,29 | BT_CLR_ALL (xóa hết bond) | 400ms | — | L3 |

**V5 Aggressive:** timeout giảm mạnh (35–50 → 18–35ms) và **8 combo thường giới hạn `layers = <0>`** — không còn chặn nhập số 45/56 trên NUM, Copy/Paste trên L1, hay đè shortcut WM. **Combo U+O (Ctrl+Backspace) đã xóa**: thay bằng giữ 36 (L1) → Ctrl thuần (15) → Bksp (39). Đánh giá qua **Timing Lab** trong trainer trước khi tinh chỉnh tiếp.

**Custom Shift** (mod-morph, cả hai Shift): `,` +Shift = `!` · `.` +Shift = `?` — không đổi thành `<`/`>`.

---

## ✨ Tính năng đặc biệt

- **Menu (L0-35)** = `&kp K_APP` (keyboard Context Menu — đối tượng đang focus). **Right Click (L1-35)** = `&mkp RCLK` (mouse HID — tại vị trí con trỏ). Đã bật `CONFIG_ZMK_POINTING=y` (không tắt vì L1 còn dùng).
- **Screenshot Tap/Hold** (L1 vị trí 10): tap = PrtSc, hold ≥220ms = GUI+Shift+S. Hold-Tap riêng `ht_screenshot` (`hold-preferred`), **không** đụng timing HRM. Trên Sway: tự ánh xạ Super+Shift+S sang screenshot tool nếu muốn.
- **Macro `<=` `>=`**: `zmk,behavior-macro` gửi 2 ký tự HID tuần tự (`LT`→`EQUAL`, `GT`→`EQUAL`).
- **Space+Exit**: macro `&macro_tap &kp SPACE &to 0`.
- **Bluetooth**: BT_SEL 0–3 tại L3; **BT_CLR_ALL = combo Esc + F11** (chỉ L3, timeout 400ms) — chống tai nạn xóa bond khi ấn nhầm hàng BT, đặc biệt khi One-shot L3 đang chờ phím kế tiếp. BT_CLR_ALL xóa bond trên tất cả profile của cả 2 nửa; sau clear phải Remove thiết bị phía host và pair lại.
- **Dual-boot (Windows + Linux)**: dùng **profile riêng cho từng OS** (vd Windows = BT0, Linux = BT1) — hai OS dùng chung địa chỉ BT vật lý của laptop nên bond chung 1 profile sẽ xung đột (triệu chứng: `AuthenticationFailed`, connect→disconnect lặp). Nếu đã dính conflict nặng: flash **`settings_reset`** (artifact trong Actions, có sẵn trong build.yaml) vào **cả hai nửa** → xóa sạch mọi bond + split bond → flash lại firmware chính → remove thiết bị ở cả 2 OS → pair lại theo profile.
- ZMK revision **v0.3** (west.yml), không external module, RGB tắt, OLED bật, ZMK Studio bật.

---

## 🐧 Sử dụng với Linux/Sway/Tmux/Neovim

**Sway:** Giữ L1 (36) → GUI thuần + mũi tên chuyển focus; GUI+Shift + mũi tên di chuyển window; Win+Q/W/E/R/T tự binding sau.

**Tmux:** `Q+W` (hoặc giữ L1 + G) = Ctrl+B → dùng prefix mặc định: `c` window mới · `n/p` next/prev · `%`/`"` split · `o` pane · `z` zoom · `[` copy-mode · `]` paste · `d` detach · `w` chooser. Chọn window 3 one-shot: giữ 37 → tap 24 → nhả → tap số 3 → tự về Base.

**Neovim/LazyVim:** Space = Leader thuần · J+K = Esc · H+K = `:` · **One-shot NUM** nhập count: `3dd`, `5yy`, `2w`, `4gt` (giữ 37, tap 24, nhả, tap số, rồi gõ lệnh trên Base).

**Lưu ý tương thích Linux:**
- Ctrl+C/Z trong terminal = ngắt/suspend tiến trình (không phải copy/undo).
- Clipboard terminal thường là Ctrl+Shift+C/V.
- Ditto là app Windows; trên Linux dùng clipboard manager riêng (ví dụ copyq).
- Ctrl+W có thể mang nghĩa khác trong Neovim (window commands).
- Alt+Tab / screenshot cần cấu hình Sway tương ứng.

---

## 🔨 Build & Flash firmware

GitHub Actions tự build cả 2 nửa (`nice_nano_v2` + `corne_left`/`corne_right`, artifact `corne_left_studio` / `corne_right_studio`):

1. Push thay đổi → tab **Actions** → tải artifact mới nhất, giải nén.
2. Cắm cáp vào nửa cần nạp (mỗi nửa mạch độc lập).
3. Vào bootloader: **bấm đúp nút RST vật lý**, hoặc giữ L3 rồi combo **F12+Del** (0+11).
4. Copy `.uf2` vào ổ `NICENANO` (xem [ERGONOMICS.md](docs/ERGONOMICS.md) phụ lục PowerShell).

Build cục bộ:

```powershell
west build -d build/left -b nice_nano_v2 -- -DSHIELD=corne_left -DZMK_CONFIG="C:/path/to/corne1/config"
```

> Lưu ý ZMK Studio: nếu đã remap persistent bằng Studio, keymap lưu trên thiết bị có thể đè layout mới sau khi flash — kiểm tra/reset keymap trong Studio khi cần.

---

## 📡 Bluetooth re-pair

Sau khi bật **Mouse Emulation**, HID report descriptor thay đổi: nếu host không nhận chuột phải qua BLE → **Remove thiết bị trên host và ghép đôi lại** (không cần xóa bond trên bàn phím; muốn re-pair hoàn toàn mới dùng BT_CLR_ALL tại L3).

---

## 🎓 Trainer & Monkeytype Visualizer

**Trainer** — mở thẳng `docs/trainer.html` (không cần server):
- 12 chế độ: English · Vietnamese · **Việt Telex** (engine nhúng) · Code · **HRM Drill** · Shift !? · **Layer Drill** · Combo Drill · **Nav EDIT** · Thực chiến Dev · 📖 Học trình 18 bài · 📊 Analytics · **⏱ Timing Lab**.
- **Timing Lab (V5.1):**
  - **7+ timing profile** (original-v4 · **corne-v5-aggressive — ĐÃ FLASH** · urob-reference *tham khảo, không phải bản sao Urob* · experimental-230 · combo-only · hrm-only · custom) kèm **Create / Clone / Rename / Edit / Save / Delete (có xác nhận) / Import** + numeric validation. Chọn profile chỉ *mô tả* cấu hình firmware — không reprogram bàn phím; profile được phân biệt ĐÃ FLASH / DỰ KIẾN / THAM KHẢO.
  - **Immutable session snapshot:** mỗi lần test lưu cả snapshot HRM+combo tại thời điểm test (sessionId, timestamp, layoutVersion, USB/BLE, notes, sample size) — sửa profile không đổi kết quả lịch sử; schema cũ được migration tương thích, không dùng `localStorage.clear()`.
  - **Combo Test:** Isolated / After Typing (kiểm Prior Idle) / Repeated (10/20/50/custom) — đếm riêng correct · incorrect · missed · suspected accidental · unexpected modifiers · skipped · unobservable; bỏ qua OS auto-repeat; Bootloader chỉ doc-only.
  - **Rolling & Telex Test:** roll `jkl;`… và telex raw (`hôm,`, `lamf`…) — dấu câu lệch (vd `-` thay `,`) = nghi misfire.
  - **HRM Test đủ 8 phím** + Tap Accuracy / Cross-hand / Same-hand (giải thích bilateral có thể chặn) / After Typing / Quick Tap / Long Press / Multi-modifier / Mixed HRM+Combo.
  - **English Typing Test:** inter-key interval trung vị (host timing) + phát hiện accidental.
  - **Compare:** Configuration Comparison + Performance Comparison (WPM-adjacent metrics, success rate, misfire rate, sample size; hiển thị No Data / Insufficient Evidence khi thiếu mẫu; không gộp U+O của Original vào so sánh với V5).
  - **Advisor:** bảng current / proposed / reason / evidence / n / confidence / trade-off / retest — đổi MỘT tham số mỗi lần; n<10 = low confidence; **Generated recommendation — review before applying**.
  - **Export:** JSON · CSV · Markdown report · **ZMK timing config** (dùng đúng tên node `hml/hmr/hml_f/hmr_f/combo_*` của corne.keymap, không tạo duplicate node).
  - Đo lường ghi rõ: host event timing / inter-key interval / prompt-to-response — physical switch timing và internal firmware timing KHÔNG quan sát được qua browser.
- Học trình gate 5 lần/bài, chuột phải = ∞ Endless; Analytics đo WPM/độ trễ theo phím/ngón, gợi ý tinh chỉnh HRM theo **hai nhóm 200/250ms**, gợi ý RPIM combo — dữ liệu localStorage (`corne_reps`, `corne_lessons`, `corne_hist`, `corne_speed`, `corne_speedlog`, `best_*`) được giữ nguyên.
- Lưu ý: trainer chỉ thấy **KeyboardEvent phía host** — không xác nhận được bạn thực sự đang ở layer nào trên firmware; bài Layer Drill dùng state mô phỏng + chuỗi phím kỳ vọng.

**Monkeytype Visualizer** — extension Chrome hiển thị layout thật khi gõ trên Monkeytype:

1. `chrome://extensions/` → bật Developer mode → **Load unpacked** → chọn thư mục `split-keyboard-for-monkeytype/`.
2. Mở monkeytype.com → nút **Split** (góc dưới phải) → **Demo**.
3. Sau khi đổi keymap: chạy `python make_corne_data.py && python patch_extension.py` rồi bấm Reload extension.

> JSON JSON VIA/standalone là **approximation**: HRM → mod-tap, Repeat → Rep, `&tog_off` → TG, macro `<=` hiển thị ký tự đầu, BT/Space+Exit không có keycode tương đương (xem ghi chú `notes` trong `corne_standalone_data.json`).
