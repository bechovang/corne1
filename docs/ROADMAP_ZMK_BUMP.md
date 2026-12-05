# 🗺️ ROADMAP — Bump ZMK v0.3 → main

> Blueprint nâng cấp nền tảng ZMK. **Chưa thực thi** — thực hiện khi bàn phím đã ổn định 2-4 tuần trên firmware hiện tại.
> Rollback bất cứ lúc nào: `git checkout master` (west.yml/workflow chỉ đổi 2 dòng).

## Tại sao bump

| Tính năng mong muốn | Trên v0.3 | Trên main |
|---|---|---|
| Sentence Case (tự viết hoa đầu câu) | ❌ | ✅ qua module cộng đồng |
| Autocorrect (sửa lỗi gõ) | ❌ | ✅ qua module (urob) |
| Layer Lock chính thức | ❌ (unlock L3 hiện dùng `tog_off` tự viết) | ✅ |
| Tri-layer | ❌ (đã xóa — 4 layer momentary + Lock/One-shot) | Native `&tri_layer` (nếu cần tái sử dụng) |
| Behaviors mới, fix BLE/pin nhiều năm | ❌ | ✅ |
| Pointing device (trackball tương lai) | ❌ | ✅ |

## Những gì phải đổi (khi triển khai)

1. `config/west.yml`: `revision: v0.3` → `revision: main`
2. `.github/workflows/build.yml`: workflow `@v0.3` → `@main`
   ⚠️ **Bắt buộc** — workflow cũ ghim image build theo v0.3, không build được ZMK main.
3. `build.yaml`: **board target đổi cú pháp** (Zephyr 4.1 — đã verify từ blog ZMK 12/2025):
   - `nice_nano_v2` ❌ không còn tồn tại
   - → **`nice_nano//zmk`** (board `nice_nano` @ revision 2.0.0 mặc định + qualifier `/zmk` **bắt buộc** với mọi board trong tree ZMK)
   - Format tổng quát: `board@revision/soc-qualifier/variant`

## ⚠️ Phát hiện từ lần thử thật (đã revert)

Đã thử bump thật trên branch (đã xóa): ngay lần build đầu gặp lỗi **board variant** ở trên — tức các bước 2-3 trong quy trình là cần thiết và đã có sẵn đáp án. Các file config/dtsi chưa kịp chạm tới nên chưa biết còn lỗi gì phía sau.

## Checklist các file dễ vỡ khi build (soi theo thứ tự)

1. **`config/corne.conf`** — tên `CONFIG_*` có thể đổi/thanh lý giữa các bản Zephyr. Nguy hiểm âm thầm: option cũ bị bỏ qua **không báo lỗi** (RGB/sleep đột nhiên vô hiệu). Đối chiếu từng dòng với docs ZMK mới.
2. **`config/corne.dtsi` + `corne.overlay`** — điểm rủi ro CAO NHẤT: OLED I2C, matrix GPIO, led_strip WS2812 (binding đổi từ SPI sang SPI-precomposed ở Zephyr mới), ext-power.
3. **`config/corne.keymap`** — ít rủi ro nhất (keycode `MINUS`/`COLON`... đã đúng chuẩn ZMK hiện hành).
4. **Combos/mod-morph/macro/tog_off** — cú pháp ổn định nhiều năm, vẫn nên test.

## Quy trình (khi triển khai)

```
Bước 0: commit mọi thứ, tag backup (git tag zmk-v0.3-final trên master)
Bước 1: branch bump-zmk, đổi west.yml + build.yml + build.yaml (board target)
Bước 2: push branch -> Actions build riêng cho branch
Bước 3: đọc lỗi build, fix từng commit trên branch
Bước 4: build xanh -> nạp THỬ bên trái trước (bên phải giữ bản cũ dùng được)
Bước 5: gõ 1-2 ngày xác nhận BLE/pin/OLED -> merge master, nạp bên còn lại
```

## Sau khi bump xanh — mở khóa tiếp

- [ ] **Layer Lock**: thêm module `zmk-behavior-layer-lock` vào west.yml projects
- [ ] **Sentence Case**: port module Getreuer / bản port cộng đồng
- [ ] **Autocorrect**: module urob + dictionary (ăn ~vài chục KB flash)
- [ ] **Tri-layer native**: nếu muốn tái thêm L1+L2→L3, dùng `&tri_layer` native thay vì node `conditional_layers` (layout hiện tại không còn tri-layer)
- [ ] **Extension**: nâng hiển thị HRM/mods (hiện là keycode tĩnh — phải đụng renderer bundle `key.labels`, không phải sửa DEMO_DATA)

## 📚 Tài liệu tham khảo bắt buộc

- **[getreuer/qmk-keymap](https://github.com/getreuer/qmk-keymap)** — keymap tham khảo chính của Pascal Getreuer (tác giả hầu hết các tính năng nâng cao: Custom Shift Keys, Repeat Key, Select Word, Sentence Case, Autocorrect, Layer Lock, Super Leader). *Đã clone local tại `C:\Users\Admin\Desktop\GIT CLONE\qmk-keymap-ref`.*
  - **Đã port sang keymap này:** Custom Shift (mod-morph `,`→`!` `.`→`?`), Repeat (`&key_repeat`), Caps Word (F+J), cụm EDIT (Undo/Select Word/Alt+Tab)
  - **Còn lại — tham khảo khi bump:** Sentence Case, Autocorrect, Layer Lock, Super Leader (leader key), Cyclotab, Magic Key
  - Khi bump ZMK main, đối chiếu cách module của Getreuer xử lý từng tính năng để port logic sang ZMK module tương ứng
- **Blog ZMK Zephyr 4.1:** [zmk.dev/blog/2025/12/09/zephyr-4-1](https://zmk.dev/blog/2025/12/09/zephyr-4-1) — nguồn chính thức cho cú pháp board variant `nice_nano//zmk`

## Trạng thái

- [x] Viết blueprint (file này) — kèm cú pháp board mới đã verify từ blog chính thức
- [ ] Chờ bàn phím ổn định -> thực thi quy trình 5 bước
