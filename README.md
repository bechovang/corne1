# Corne Keyboard ZMK Firmware & Monkeytype Visualizer

Repository cấu hình firmware **ZMK** cho bàn phím cơ công thái học **Corne (crkbd - 42 phím)** sử dụng vi điều khiển **nice!nano v2**, tích hợp sẵn công cụ giả lập & hiển thị bàn phím trực tiếp trên [Monkeytype.com](https://monkeytype.com).

---

## 📑 Mục lục
1. [Cấu trúc thư mục](#cấu-trúc-thư-mục)
2. [Cấu hình Firmware ZMK](#cấu-hình-firmware-zmk)
   - [corne.conf (Tính năng & Phần cứng)](#corneconf)
   - [corne.keymap (Layout & Layers)](#cornekeymap)
3. [Tích hợp Monkeytype Visualizer](#tích-hợp-monkeytype-visualizer)
   - [Tính năng nổi bật](#tính-năng-nổi-bật)
   - [Hướng dẫn cài đặt nhanh](#hướng-dẫn-cài-đặt-nhanh)
4. [Tùy biến & Cập nhật Layout](#tùy-biến--cập-nhật-layout)

---

## 📁 Cấu trúc thư mục

```text
corne1/
├── .github/workflows/build.yml     # Workflow tự động build firmware ZMK bằng GitHub Actions
├── build.yaml                      # Ma trận định nghĩa board nice_nano_v2 & shields (left/right)
├── config/
│   ├── corne.conf                  # Cấu hình tính năng ZMK (Bluetooth, Display OLED, Sleep, RGB...)
│   ├── corne.keymap                # Sơ đồ phím 42 nút chia 3 layers (Default, Lower, Raise)
│   ├── corne.overlay / corne.dtsi  # Cấu hình phần cứng DeviceTree (GPIO, Matrix, Displays, LEDs)
│   ├── corne_via_layout.json       # Layout chuẩn VIA JSON backup
│   └── west.yml                    # Zephyr West manifest
├── split-keyboard-for-monkeytype/  # Chrome Extension hiển thị Corne 42 phím trên Monkeytype
│   ├── manifest.json
│   ├── halcyon-monkeytype.js       # Script đã nhúng sẵn layout 42 phím Corne ZMK
│   └── icons/
├── docs/
│   ├── KEYMAP_GUIDE.md             # Hướng dẫn chi tiết keymap (4 layer, HRM, combos)
│   ├── ERGONOMICS.md               # Ergonomics: đặt tay, tư thế, xử lý mỏi út/cái, đệm kê tay + workflow nạp firmware
│   ├── layout_cheatsheet.html      # Cheat sheet in A4: sơ đồ 4 layer + combos + tham số HRM
│   └── trainer.html                # Web luyện gõ Corne: 10 chế độ + Học trình 17 bài (gate 5 lần) + ∞ Endless + 📊 Analytics
├── make_corne_data.py              # Script ánh xạ ma trận 8x6 của Corne vào format dữ liệu Extension
└── patch_extension.py              # Script cập nhật layout vào extension
```

---

## ⚙️ Cấu hình Firmware ZMK

### `corne.conf`
- **Khử nhiễu phím (Debounce):** 3ms cho độ phản hồi nhanh và chính xác.
- **Bluetooth (BLE):**
  - Công suất phát tăng cường: `CONFIG_BT_CTLR_TX_PWR_PLUS_8=y` (+8dBm) cho kết nối xuyên vật cản cực tốt.
  - Sửa lỗi hiển thị pin trên Windows: `CONFIG_BT_GATT_ENFORCE_SUBSCRIPTION=n`.
  - Tối ưu bộ đệm BLE: `CONFIG_BT_BUF_ACL_RX_SIZE=512`.
- **Màn hình OLED:** Bật hiển thị với hàng đợi riêng biệt (`CONFIG_ZMK_DISPLAY_WORK_QUEUE_DEDICATED=y`).
- **Quản lý pin & Sleep:**
  - `CONFIG_ZMK_IDLE_TIMEOUT=150000` (2.5 phút vào chế độ rảnh).
  - `CONFIG_ZMK_SLEEP=y` với `CONFIG_ZMK_IDLE_SLEEP_TIMEOUT=900000` (15 phút tự động ngủ sâu tiết kiệm pin).
- **RGB Underglow:** Hiệu ứng khởi động, giới hạn độ sáng tối đa 30% để duy trì pin, tự động tắt khi không gõ.
- **ZMK Studio:** Bật sẵn tính năng remap phím qua ZMK Studio USB.

### `corne.keymap`
4 Layer, tối ưu cho dev Neovim/Tmux/Linux theo phong cách Urob (Timeless HRM) + Sunaku (symbol layout):
1. **Layer 0 (QWERTY — chuẩn 36-key + 6 macro):** QWERTY + **Home Row Mods bilateral** (giữ A/S/D/F, J/K/L/; = GUI/Alt/Ctrl/Shift), **Custom Shift** (Shift+`,`=`!`, Shift+`.`=`?`). Thumb trái = **Magic Caps** (CapsWord · giữ L2) · **Bksp** (giữ L2) · **Tab** (giữ L3); Thumb phải = **Enter** (giữ L3) · **Space** (giữ L1) · **Repeat** (lặp phím · giữ L1). 6 phím cột ngoài = macro cố định mọi layer: Esc · Ctrl+⇧ (đổi EVKey) · Ctrl+Z · Del · ' · Win+V.
2. **Layer 1 (NAV-WM):** Giữ `Space` — điều hướng vim-style (H J K L), window manager (Super+QWERT), media, Tmux prefix, **cụm EDIT** (Undo / Select Word / Alt+Tab).
3. **Layer 2 (SYMBOL):** Giữ `Bksp` — ký tự code xếp theo luồng gõ: ngoặc `{}` `[]` `()` thẳng cột dọc, `_-|~+:=` hàng nghỉ, `'` `"` `;` tiện tay.
4. **Layer 3 (NUM-FN):** Giữ `Tab` (trái) / `Enter` (phải) / hoặc **tri-layer Space+Bksp** — Numpad bên PHẢI, F1–F12 + Bluetooth bên trái.

**Combos (chập 2 phím):** `J+K` → Esc · `K+L` → Backspace · `L+;` → Del · `C+V` → Tab · `F+J` → Caps Word · `Q+W` → Ctrl+B (Tmux) · giữ Layer 3 + `Tab+Bksp` → Bootloader.

---

## 🎯 Tích hợp Monkeytype Visualizer

Extension **Split Keyboard for Monkeytype** (được tùy biến từ repo [GordonMohrin/split-keyboard-for-monkeytype](https://github.com/GordonMohrin/split-keyboard-for-monkeytype)) giúp hiển thị layout Corne thực tế ngay bên dưới bài gõ.

### Tính năng:
- **Đầy đủ 42 phím:** Thể hiện chính xác 2 vế tách đôi của Corne với độ nghiêng cột công thái học (column-staggered).
- **Chỉ dẫn phím tiếp theo:** Tự động khoanh sáng viền vàng phím cần bấm tiếp theo theo thời gian thực.
- **Hiển thị bàn tay & ngón:** Có hình ảnh 2 bàn tay chỉ rõ ngón tay nào phụ trách phím sắp bấm.
- **Hoạt động độc lập (Không cần cắm cáp HID):** Do bàn phím Corne chạy ZMK Bluetooth không sử dụng giao thức Raw HID của QMK/Vial, extension đã được tích hợp sẵn dữ liệu layout vào chế độ độc lập (Standalone / Demo).

### Hướng dẫn cài đặt nhanh vào Google Chrome:
1. Mở trình duyệt Chrome, truy cập: `chrome://extensions/`
2. Bật công tắc **Chế độ dành cho nhà phát triển** (Developer mode) ở góc trên bên phải.
3. Bấm nút **Tải tiện ích đã giải nén** (*Load unpacked*).
4. Chọn thư mục:
   ```text
   C:\Users\Admin\Desktop\GIT CLONE\corne1\split-keyboard-for-monkeytype
   ```
5. Mở trang [monkeytype.com](https://monkeytype.com):
   - Nhìn xuống góc dưới bên phải màn hình, bấm vào nút **Split**.
   - Bấm nút **Demo** (hoặc chọn hiển thị layout Corne).
   - Layout Corne 42 nút và bàn tay hướng dẫn sẽ hiện ra ngay bên dưới bài gõ!

---

## 🎓 Luyện gõ với Trainer (docs/trainer.html)

Mở thẳng file `docs/trainer.html` bằng trình duyệt — không cần server.

- **10 chế độ:** Từ tiếng Anh · Tiếng Việt · **Việt Telex** (engine telex nhúng, không cần EVKey) · Code · HRM Drill · **Shift !?** (mod-morph) · Layer Drill · Combo Drill · **Nav EDIT** · Thực chiến Dev
- **📖 Học trình 17 bài:** mỗi bài 1 tình huống thực tế, hoàn thành đủ **5 lần** mới mở bài tiếp (Enter tự quay lại bài cho đến khi đủ); chuột phải vào bài = ∞ Endless
- **📊 Analytics:** đồ thị WPM + độ trễ trung vị theo thời gian, thạo theo 10 ngón tay, bảng xếp hạng phím A/B/C/D, so sánh giai đoạn, và **gợi ý tinh chỉnh timing tự động** (tapping-term / quick-tap từ tốc độ gõ; RPIM từ khoảng nghỉ trước chord đo được trong Combo Drill) — mỗi phiên hoàn thành lưu 1 snapshot độ trễ, đủ dữ liệu để chỉnh `corne.keymap` theo số liệu thật
- Bàn phím ảo vật lý + bàn tay SVG highlight ngón gõ; combo `Esc/Tab/Bksp/Del/CapsWord` đều có drill riêng

---

## 🛠️ Tùy biến & Cập nhật Layout khi đổi Keymap

Khi bạn thay đổi phím trong [config/corne.keymap](config/corne.keymap) và muốn cập nhật lại lên visualizer:
1. Cập nhật mã phím trong file `make_corne_data.py`.
2. Chạy lệnh:
   ```powershell
   python make_corne_data.py
   python patch_extension.py
   ```
3. Vào lại `chrome://extensions/` và bấm nút **Reload (🔄)** tại extension để áp dụng ngay.
