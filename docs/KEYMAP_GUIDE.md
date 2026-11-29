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
     * `tapping-term-ms = <280>`: Ngưỡng thời gian an toàn.
     * `quick-tap-ms = <175>`: Bấm đúp phím hàng nghỉ để lặp ký tự (ví dụ gõ nhanh `dd`, `ff`, `jj`, `kk`).
     * `flavor = "balanced"` + `hold-trigger-on-release`.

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
* **Cụm 6 phím ngón cái (Thumbs):**
  * **Trái 1 (`LCTRL`):** Phím Ctrl rời để dễ bấm các lệnh terminal một tay.
  * **Trái 2 (`lt 1 SPACE`):** Bấm nhả là `Dấu cách (Space)`, giữ là chuyển sang **Layer 1 (NAV-WM)**.
  * **Trái 3 (`TAB`):** Phím Tab thuận tay ngón cái.
  * **Phải 1 (`ENTER`):** Phím Enter chính.
  * **Phải 2 (`lt 2 BSPC`):** Bấm nhả là `Backspace`, giữ là chuyển sang **Layer 2 (SYMBOL)**.
  * **Phải 3 (`lt 3 DEL`):** Bấm nhả là `Delete`, giữ là chuyển sang **Layer 3 (NUM-FN)**.
* **Hai phím đặc biệt ở cột ngoài:**
  * `REPEAT` (`&key_repeat`): Bấm để lặp lại phím vừa gõ trước đó (tránh đúp ngón mỏi tay khi gõ từ kép như `look`, `call`, hoặc lệnh Vim `dd`).
  * `CAPSWORD` (`&caps_word`): Bật chế độ tự động viết hoa (thích hợp viết hằng số như `API_SECRET_KEY`), tự ngắt khi bấm Space/Enter.

---

### Sơ đồ Layer 1: Navigation, Sway WM & Media (NAV-WM)
*Kích hoạt: Giữ phím `SPACE` (ngón cái trái).*
```text
,--------------------------------------------------.  ,--------------------------------------------------.
|  ---   | Super+Q| Super+W| Super+E| Super+R| Super+T|  | HOME  | PG_DN | PG_UP |  END  | PRTSCR|  ---   |
|  ---   |  LGUI  |  LALT  | LCTRL | LSHFT | Ctrl+B |  | LEFT  | DOWN  |  UP   | RIGHT |  INS  |  ---   |
|  ---   |  Prev  | Play/Pa| Next  | Vol-  |  Vol+  |  | MUTE  |  ---  |  ---  |  ---  |  ---  |  ---   |
`------------------------|  ---  | (HOLD)|  ---    |  |  ---  |  Mo 3 |  ---  |------------------------'
```
* **Tay phải (Navigation chuẩn Vim):**
  * Cụm mũi tên: `H` (Trái), `J` (Xuống), `K` (Lên), `L` (Phải).
  * Hàng trên: `Home`, `Page Down`, `Page Up`, `End`, `PrintScreen`.
* **Tay trái (Điều khiển Window Manager & Terminal):**
  * Hàng trên: Phím tắt quản lý cửa sổ Sway/i3 (`Super + Q` đóng cửa sổ, `Super + E/R/W/T` đổi layout hoặc workspace).
  * Hàng giữa: Các phím modifier thuần túy một chạm và macro `Ctrl + B` (Tmux Prefix).
  * Hàng dưới: Cụm đa phương tiện (Lùi bài, Play/Pause, Qua bài, Giảm âm, Tăng âm, Tắt tiếng).

---

### Sơ đồ Layer 2: Symbol & Coding (SYMBOL)
*Kích hoạt: Giữ phím `BACKSPACE` (ngón cái phải).*
```text
,--------------------------------------------------.  ,--------------------------------------------------.
|  ---   |   !    |   @    |   #   |   $   |   %    |  |   ^   |   &   |   *   |   (   |   )   |  ---   |
|  ---   |   `    |   ~    |   \   |   |   |   +    |  |   -   |   =   |   [   |   ]   |   :   |  ---   |
|  ---   |   _    |   #    |   <   |   >   |   ?    |  |   {   |   }   |  ---  |  ---  |  ---  |  ---   |
`------------------------|  ---  |  Mo 3 |  ---    |  |  ---  | (HOLD)|  ---  |------------------------'
```
* **Thiết kế thân thiện với Bigram lập trình:**
  * Cặp ngoặc nằm cạnh nhau: `(` `)` ở hàng số, `[` `]` ở hàng giữa, `{` `}` ở hàng dưới.
  * Các ký tự hay kết hợp nằm sát nhau để vuốt ngón:
    * `-` cạnh `=` tạo nhanh `->` hoặc `=>`.
    * `<` cạnh `>` cho cú pháp HTML/Generics.
    * `:` cạnh `=` tạo `:=` (Go/Python).

---

### Sơ đồ Layer 3: Numpad, Functions & Bluetooth (NUM-FN)
*Kích hoạt: Giữ phím `DELETE` (ngón cái phải ngoài cùng) HOẶC giữ đồng thời cả 2 phím ngón cái.*
```text
,--------------------------------------------------.  ,--------------------------------------------------.
|BOOTLOAD|   F1   |   F2   |   F3  |   F4  |   F5   |  |   7   |   8   |   9   |   +   |   *   |BOOTLOAD|
| SYS_RST|   F6   |   F7   |   F8  |   F9  |  F10   |  |   4   |   5   |   6   |   -   |   /   | SYS_RST|
| BT_CLR |  BT_0  |  BT_1  |  BT_2 |  BT_3 |  F11   |  |   1   |   2   |   3   |   0   |   .   |   =    |
`------------------------|  ---  |  ---  |  ---    |  |  ---  |  ---  | (HOLD)|------------------------'
```
* **Tay phải:** Bàn phím số Numpad đầy đủ chuẩn máy tính kế toán kèm các phép tính `+`, `-`, `*`, `/`, `=`.
* **Tay trái:** Hàng phím chức năng `F1` đến `F11`.
* **Cài đặt & Kết nối Bluetooth:**
  * `BT_0` đến `BT_3`: Chuyển giữa các profile thiết bị Bluetooth 0–3.
  * `BT_CLR`: Xóa kết nối Bluetooth hiện tại để ghép đôi lại.
  * `BOOTLOAD`: Kích hoạt chế độ Bootloader (mở ổ đĩa `NICENANO` mà không cần bấm 2 lần nút reset vật lý).

---

## 3. Danh Sách Phím Tắt Combo (Chập 2 phím)

| Phím bấm đồng thời | Vị trí phím | Chức năng | Ứng dụng thực tế |
| :--- | :--- | :--- | :--- |
| **`J` + `K`** | Hai ngón tay trỏ & giữa phải | **`Escape`** | Thoát Insert Mode trong Neovim cực nhanh |
| **`D` + `F`** | Hai ngón tay giữa & trỏ trái | **`Tab`** | Thụt lề code một tay không cần với ngón cái |
| **`F` + `J`** | Hai ngón trỏ của hai tay | **`Caps Word`** | Viết hoa chuỗi ký tự/hằng số biến |
| **`Q` + `W`** | Ngón út & áp út trái | **`Ctrl + B`** | Tmux Prefix bằng một nhịp nhấn tay trái |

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
2. Bấm vào lần build mới nhất và cuộn xuống mục **Artifacts** tải `firmware.zip`.
3. Giải nén được 2 file:
   * `corne_left_studio.uf2`
   * `corne_right_studio.uf2`
4. Cắm cáp USB vào nửa **bên trái** của bàn phím.
5. Nhấn nút `BOOTLOAD` trên Layer 3 (hoặc bấm đúp nút Reset vật lý trên mạch nice!nano).
6. Ổ đĩa ảo `NICENANO` xuất hiện trên máy tính -> Kéo thả file `corne_left_studio.uf2` vào ổ đĩa. Sau khi nạp xong ổ đĩa sẽ tự ngắt.
7. Lặp lại bước 4-6 cho nửa **bên phải** với file `corne_right_studio.uf2`.
