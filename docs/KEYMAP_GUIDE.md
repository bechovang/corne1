# Hướng Dẫn Chi Tiết Bản Keymap Corne 42-Key (ZMK)
> **Tối ưu hóa chuyên sâu cho:** Neovim + Tmux + Sway/i3/Hyprland + Lập trình  
> **Tác giả cấu hình:** ZMK Community Best Practices (Urob's Timeless Home Row Mods)  
> **Tương thích:** Nick Coutsos Keymap Editor & ZMK Studio  

---

## 1. Triết lý Thiết kế Keymap (Design Philosophy)

1. **Quy tắc 36-phím trung tâm (36-key mindset):**
   * Giữ 100% thao tác gõ chữ, điều hướng Vim, tổ hợp phím tắt Window Manager và gõ ký tự lập trình trong phạm vi ngón tay di chuyển tối đa **1 ô** tính từ hàng nghỉ (Home Row).
   * 6 phím ở 2 cột ngoài cùng (cột ngón út mở rộng) chỉ dành cho các tính năng tiện ích hỗ trợ (`Repeat`, `Caps Word`, `Escape`, `Tab`, `Media`, v.v.), không dùng cho việc gõ liên tục.

2. **Urob's Timeless Home Row Mods (GACS bilateral):**
   * Thứ tự ngón: **Super (GUI) - Alt - Ctrl - Shift** (tính từ ngón út vào ngón trỏ ở cả hai tay).
   * **Bilateral (phân bổ chéo tay):** Khi bấm giữ phím modifier ở tay trái, nó chỉ kích hoạt thành mod khi bạn gõ phím bên tay phải hoặc cụm ngón cái. Điều này loại bỏ hoàn toàn hiện tượng "nuốt chữ" khi gõ lướt nhanh cùng một bên tay.
   * **Chống bấm nhầm (False positives):**
     * `require-prior-idle-ms = <150>`: Bàn phím phải nghỉ ít nhất 150ms trước khi bấm thì mới kích hoạt Mod. Khi đang gõ văn bản nhanh liên tục, mọi phím hàng nghỉ 100% luôn là chữ thường.
     * `tapping-term-ms`: Chia theo độ khỏe từng ngón — `215ms` cho ngón trỏ & giữa (`D, F, J, K` qua `&hml_f`/`&hmr_f`), `280ms` cho ngón áp út & út (`A, S, L, ;` qua `&hml`/`&hmr`).
     * Thumb Layer-Tap: Space dùng `&lt_spc` (`tap-preferred`, `185ms`, `quick-tap-ms = <150>`, `require-prior-idle-ms = <100>`) để chống dính Layer khi gõ nhanh; `Tab, Enter, Bksp` dùng `&lt` (`balanced`, `190ms`, `quick-tap-ms = <150>`).
     * `quick-tap-ms = <175>`: Bấm đúp phím hàng nghỉ để lặp ký tự (ví dụ gõ nhanh `dd`, `ff`, `jj`, `kk`).
     * `flavor = "balanced"` + `hold-trigger-on-release`.
   * **📐 Chỉnh tham số theo số liệu thật:** Mở `docs/trainer.html` → tab **📊 Analytics** — đồ thị độ trễ trung vị (so với vạch 280ms), gợi ý tapping-term/quick-tap từ tốc độ gõ của bạn, và gợi ý giá trị RPIM cho combo K+L/L+; từ khoảng nghỉ trước chord đo được trong Combo Drill. Combo RPIM hiện tại: `require-prior-idle-ms = <100>`.
   * **✅ Đã áp dụng Per-finger tapping-term:** Đã tách `hml_f`/`hmr_f` (`215ms`) cho trỏ+giữa (`D, F, J, K`) và giữ `hml`/`hmr` (`280ms`) cho út+áp út (`A, S, L, ;`), kèm tách riêng `&lt_spc` cho Space. Nếu Analytics cho thấy vẫn bị dính hoặc chậm, có thể tinh chỉnh tiếp từng nhóm.

---

## 2. Chi Tiết Các Tầng Phím (Layers)

### Sơ đồ Layer 0: Base Layer (QWERTY + GACS Timeless HRM)
```text
,--------------------------------------------------.  ,--------------------------------------------------.
| TAB    |   Q   |   W   |   E   |   R   |   T     |  |   Y   |   U   |   I   |   O   |   P   |  BSPC  |
| ESC    | A(GUI)| S(ALT)| D(CTL)| F(SFT)|   G     |  |   H   | J(SFT)| K(CTL)| L(ALT)| ;(GUI)|   '    |
| REPEAT |   Z   |   X   |   C   |   V   |   B     |  |   N   |   M   |   ,   |   .   |   /   |CAPSWORD|
`------------------------| LCTRL |SP(Nav)|  TAB    |  | ENTER |BSP(Sym)|DEL(Num)|------------------------'
```
* **Hàng nghỉ (Home Row):**
  * Tay trái: `A` (Super), `S` (Alt), `D` (Ctrl), `F` (Shift)
  * Tay phải: `J` (Shift), `K` (Ctrl), `L` (Alt), `;` (Super)
* **Cụm 6 phím ngón cái (Thumbs) — Triết lý Callum / Seniply (Layer bên trái, tay phải 0ms trễ):**
  * **Tay trái:** `[36 Ngoài]` `Tab` (giữ = L1 NAV-WM) · `[37 Giữa]` `&mo 2` (L2 SYMBOL thuần, 0ms) · `[38 Trong]` `&sk LSHFT` (One-Shot Shift).
  * **Tri-Layer L3 (NUM-FN):** Đè ngang `[36 + 37]` cùng lúc (L1 + L2) → tự động bật L3 NUM-FN.
  * **Tay phải (100% phím thuần, 0ms trễ):** `[39 Trong]` `&key_repeat` (Repeat) · `[40 Giữa]` `Space` thuần · `[41 Ngoài]` `Enter` thuần.
  * **Mẹo dùng `&key_repeat` (39) cho hữu ích:**
    * *Lặp thao tác/combo dài:* Sau khi bấm `U+O` (Ctrl+Bksp xóa 1 từ), `Ctrl+Z` (Undo), hoặc `Sel→`, chỉ cần nhấp nút Repeat bằng 1 ngón cái thay vì chập combo nhiều lần.
    * *Tránh Same-Finger Bigram (SFB):* Khi gõ ký tự kép (`ll`, `ss`, `ee`, `==`, `--`), gõ 1 lần rồi nhấp Repeat để hai tay luân phiên nhịp nhàng.
  * **Trái 2 (`lt 1 SPACE`):** Bấm nhả = Space, giữ = **Layer 1 (NAV-WM)**.
  * **Trái 3 (`lt 3 TAB`):** Bấm nhả = Tab, giữ = **Layer 3 (NUM-FN)**.
  * **Phải 1 (`lt 3 ENTER`):** Bấm nhả = Enter, giữ = **Layer 3 (NUM-FN)**.
  * **Phải 2 (`lt 2 BSPC`):** Bấm nhả = Backspace, giữ = **Layer 2 (SYMBOL)**.
  * **Tri-layer:** Giữ Space (L1) + Bksp (L2) cùng lúc → tự động bật **Layer 3**.
* **6 phím cột ngoài = macro cố định mọi layer (tinh thần 34-key + 6 bổ trợ):**
  * Góc trên trái: **Esc** (J+K vẫn cho gõ liền tay) · Góc trên phải: **Del** (L+; chord cho gõ flow)
  * Giữa ngoài trái: **Ctrl+Shift** (đổi bộ gõ EVKey Việt/Anh) · Giữa ngoài phải: **'** (nháy đơn khỏi vào Symbol)
  * Góc dưới trái: **Ctrl+Z** (Undo) · Góc dưới phải: **Win+V** (clipboard Windows)
* **`CAPSWORD`:** chỉ còn qua combo **F+J** (phím cột ngoài đã nhường cho Win+V).
* **Custom Shift Keys (Mod-Morph):**
  * Giữ **Shift (F hoặc J) + `,` = `!`** và **Shift + `.` = `?`** — vì `!` `?` dùng nhiều trong văn bản/chat còn `<` `>` chỉ dành cho code (đã có ở tầng Symbol).
  * Đã cấu hình morph với **cả Shift trái lẫn phải** (`morphs = <LSHFT RSHFT>`) để Home Row Mod bên nào cũng ăn.

---

### Sơ đồ Layer 1: Navigation, Sway WM & Media (NAV-WM)
*Kích hoạt: Giữ phím `SPACE` (ngón cái trái).*
```text
,--------------------------------------------------.  ,--------------------------------------------------.
|  ---   | Super+Q| Super+W| Super+E| Super+R| Super+T|  | HOME  | PG_DN | PG_UP |  END  | PRTSCR|  ---   |
|  ---   |  LGUI  |  LALT  | LCTRL | LSHFT | Ctrl+B |  | LEFT  | DOWN  |  UP   | RIGHT |  INS  |  ---   |
| Ctrl+Z | Ctrl+Z | Ctrl+X | Ctrl+C | Ctrl+V |  Vol+  |  | MUTE  |  ---  |  ---  |  ---  |  ---  |  ---   |
`------------------------|  ---  | (HOLD)|  ---    |  |  ---  |  Mo 3 |  ---  |------------------------'
```
* **Tay phải (Navigation chuẩn Vim):**
  * Cụm mũi tên: `H` (Trái), `J` (Xuống), `K` (Lên), `L` (Phải).
  * Hàng trên: `Home`, `Page Down`, `Page Up`, `End`, `PrintScreen`.
* **Tay trái (Điều khiển Window Manager & Terminal):**
  * Hàng trên: Phím tắt quản lý cửa sổ Sway/i3 (`Super + Q` đóng cửa sổ, `Super + E/R/W/T` đổi layout hoặc workspace).
  * Hàng giữa: Các phím modifier thuần túy một chạm và macro `Ctrl + B` (Tmux Prefix).
  * Hàng dưới: Cụm chỉnh sửa nhanh (`Ctrl+Z / X / C / V` — Undo, Cut, Copy, Paste) và âm lượng (`Vol+`, `Mute`).
* **Cụm EDIT (hàng dưới tay phải — lấy cảm hứng từ keymap Getreuer):**
  * `M` = **Undo** (`Ctrl+Z`).
  * `,` / `.` = **Select Word trái/phải** (`Ctrl+Shift+←/→` — chọn cả từ để copy/replace).
  * `/` = **Alt+Tab**, `Caps Word` = **Alt+Shift+Tab** — đổi cửa sổ ngay trên layer (lưu ý: bản binding đơn chỉ "nhảy" 1 cửa sổ mỗi lần bấm, không giữ-alt-cuộc như swapper QMK).

---

### Sơ đồ Layer 2: Symbol & Coding (SYMBOL)
*Kích hoạt: Giữ phím `BACKSPACE` (ngón cái phải).*
```text
,--------------------------------------------------.  ,--------------------------------------------------.
|  ---   |   !    |   @    |   #   |   $   |   %    |  |   ^   |   &   |   {   |   }   |   *   |  ---   |
|  ---   |   _    |   ~    |   \   |   |   |   +    |  |   -   |   =   |   [   |   ]   |   :   |   "    |
|  ---   |   `    |   ;    |   <   |   >   |   ?    |  |  ---  |  ---  |   (   |   )   |  ---  |  ---   |
`------------------------|  ---  |  Mo 3 |  ---    |  |  ---  | (HOLD)|  ---  |------------------------'
```
* **Thiết kế thân thiện với Bigram lập trình:**
  * **3 cặp ngoặc thẳng cột dọc** trên 2 cột ngón giữa & áp út tay phải: `{` `}` (I, O — hàng trên), `[` `]` (K, L — hàng nghỉ), `(` `)` (`,` `.` — hàng dưới). Mở/đóng ngoặc theo phản xạ cơ học cùng ngón.
  * `-` cạnh `=` tạo nhanh `->`, `=>`; `<` cạnh `>` cho HTML/Generics; `:` cạnh `=` cho `:=` (Go/Python).
  * `_` (snake_case, biến môi trường) ở **hàng nghỉ** phím A — tần suất cao, không đẩy xuống ngón út.
  * `"` nháy kép ở tầng Symbol (phím `'`) — gõ chuỗi chỉ 1 nhịp thumb + ngón út phải.
  * `;` ở tầng Symbol (phím X) — kết thúc lệnh không phải với tay. (Phím X ở Layer 0 vẫn là chữ X bình thường.)

---

### Sơ đồ Layer 3: Functions & Bluetooth (TRÁI) + Numpad (PHẢI)
*Kích hoạt: Giữ `TAB` (thumb trái) HOẶC `ENTER` (thumb phải), HOẶC giữ `Space + Bksp` cùng lúc (tri-layer).*
```text
,--------------------------------------------------.  ,--------------------------------------------------.
|  F12   |  F1    |  F2    |  F3   |  F4   |  F5    |  |   7   |   8   |   9   |   +   |   *   |  ESC   |
| SYS_RST|  F6    |  F7    |  F8   |  F9   |  F10   |  |   4   |   5   |   6   |   -   |   /   |SYS_RST |
| BT_CLR | BT_0   | BT_1   | BT_2  | BT_3  |  F11   |  |   1   |   2   |   3   |   0   |   .   |   =    |
`------------------------|  ---  |  ---  | (HOLD)  |  |  ---  |  ---  | (HOLD)|------------------------'
```
* **Tay phải (Numpad chuẩn):** Số `7-8-9 / 4-5-6 / 1-2-3-0` xếp đúng như numpad máy tính kèm `+ - * / . =` — giữ layer bằng **thumb trái (Tab)** thì tay phải gõ số như bàn phím thật; giữ bằng thumb phải (Del) thì dùng cho F-keys/Bluetooth.
* **Tay trái:** Hàng phím chức năng `F1`–`F12`.
* **Cài đặt & Kết nối Bluetooth:**
  * `BT_0` đến `BT_3`: Chuyển giữa các profile thiết bị Bluetooth 0–3.
  * `BT_CLR`: Xóa kết nối Bluetooth hiện tại để ghép đôi lại.
  * **Bootloader:** KHÔNG còn nút đơn — là **combo Tab + Bksp** (2 phím góc trên ngoài cùng, gắn theo vị trí vật lý), chỉ kích hoạt khi đang giữ Layer 3. Mở ổ `NICENANO` không cần bấm đúp nút reset vật lý.
  * `SYS_RST`: Chỉ **khởi động lại mạch** (KHÔNG xóa bond Bluetooth — muốn re-pair phải dùng `BT_CLR` hoặc Forget thiết bị trên máy tính).

---

## 3. Danh Sách Phím Tắt Combo (Chập 2 phím)

| Phím bấm đồng thời | Vị trí phím | Chức năng | Ứng dụng thực tế |
| :--- | :--- | :--- | :--- |
| **`J` + `K`** | Hai ngón tay trỏ & giữa phải | **`Escape`** | Thoát Insert Mode trong Neovim cực nhanh |
| **`K` + `L`** | Hai ngón giữa & áp út phải | **`Backspace`** | Xóa lùi tại chỗ — RPIM 100ms chống nhầm khi cuộn Vim jkl; |
| **`C` + `V`** | Hai ngón áp út & giữa trái | **`Tab`** | Thụt lề/autocomplete — bigram "cv" hiếm nên không đụng gõ chữ |
| **`L` + `;`** | Hai ngón áp út & út phải | **`Delete`** | Xóa tới — cụm chỉnh sửa K+L / L+; liền mạch |
| **`Q` + `W`** | Ngón út & áp út trái | **`Ctrl + B`** | Tmux Prefix bằng một nhịp nhấn tay trái |
| **`Tab` + `Bksp`** (giữ Layer 3) | 2 góc trên trái & phải | **`Bootloader`** | Nạp firmware — combo gắn theo vị trí vật lý, chỉ ăn ở Layer 3 |

---

## 4. Hướng Dẫn Tùy Biến Qua Web & Nạp Firmware

### Cách 1: Chỉnh sửa đồ họa qua Nick Coutsos Keymap Editor (Khuyên dùng)
1. Truy cập [nickcoutsos.github.io/keymap-editor](https://nickcoutsos.github.io/keymap-editor).
2. Đăng nhập bằng GitHub và chọn repository **`bechovang/corne1`** (nhánh `master`).
3. Giao diện trực quan của toàn bộ 4 Layer sẽ hiển thị.
4. Bạn có thể bấm chọn phím để thay đổi hành vi hoặc thêm combo mới.
5. Khi bấm **Save**, công cụ sẽ commit thẳng vào repo GitHub và tự động chạy GitHub Actions để build file `.uf2`.

### Cách 2: Nạp Firmware vào bàn phím
1. Vào tab **Actions** trên repo GitHub của bạn: `https://github.com/bechovang/corne1/actions`.
2. Bấm vào lần build mới nhất và cuộn xuống mục **Artifacts** tải 2 file ZIP (trái/phải), giải nén.
3. Cắm cáp USB vào **nửa cần nạp** (mỗi nửa là mạch độc lập — nạp riêng từng bên).
4. Vào bootloader bằng **một trong 2 cách**:
   * **Bấm đúp nhanh nút RST vật lý** trên nice!nano (đèn xanh dương nhấp nháy mờ dần) — chuẩn, luôn hoạt động.
   * Hoặc giữ Layer 3 rồi bấm **2 phím góc trên trái & phải** đồng thời (combo Bootloader, vị trí vật lý 0+11).
5. Ổ đĩa ảo `NICENANO` hiện ra → copy file `.uf2` bằng PowerShell (workflow đã kiểm chứng):
   ```powershell
   # Bên trái (E: = ký tự ổ NICENANO, đổi theo máy):
   Copy-Item "C:\Users\Admin\Downloads\firmware\corne_left_studio.uf2"  "E:\" -Force
   # Đổi cáp sang bên phải, vào bootloader lại rồi:
   Copy-Item "C:\Users\Admin\Downloads\firmware\corne_right_studio.uf2" "E:\" -Force
   ```
6. Ổ tự ngắt = nạp xong. Chi tiết ergonomics đặt tay/tư thế xem thêm **[ERGONOMICS.md](ERGONOMICS.md)**.
