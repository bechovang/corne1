---
title: "Corne Keyboard ZMK — Ergonomic & Typing Workflow for Linux, Neovim, Tmux & Sway"
aliases:
  - Corne ZMK Ergonomics & Linux Neovim Workflow
  - Corne Keyboard Guide 2026
tags:
  - guide
  - hardware
  - keyboard
  - corne
  - zmk
  - ergonomics
  - linux
  - neovim
  - tmux
  - sway
  - devops
created: 2026-11-29
updated: 2026-12-05
status: complete
---

# Corne Keyboard ZMK — Tối Ưu Hóa Gõ & Layout Cho Lập Trình Viên Linux, Neovim, Tmux & Sway

> [!abstract] Tổng quan kiến trúc
> Tài liệu này tổng hợp triết lý thiết kế công thái học (Ergonomics) và cấu hình firmware ZMK cho bàn phím cơ **Corne (crkbd - 42 phím)**.
> Mục tiêu cốt lõi:
> 1. **Giải phóng triệt để ngón út (Pinky Rescue)** và đưa bàn tay về trạng thái thư giãn sinh học tự nhiên nhất.
> 2. **Tối ưu hóa phản xạ cơ bắp (Muscle Memory)** cho coder dòng lệnh: khớp chuẩn xác với hệ sinh thái **Neovim (LazyVim) + Tmux + Sway/Tiling Window Manager + DevOps Container**.
> 3. **Home Row Mods (HRM) hai nhóm timing 200/250ms (V5)** với bilateral + require-prior-idle chống misfire.
> 4. **Tích hợp trình mô phỏng thị giác (Monkeytype Visualizer)** và Trainer luyện gõ.
>
> ⚠️ **Nguồn dữ liệu layout chính là `config/corne.keymap`** — tài liệu này không nhúng keymap để tránh lệch khi cập nhật. Sơ đồ chi tiết 4 layer xem `docs/KEYMAP_GUIDE.md` và `docs/layout_cheatsheet.html`.

---

## 1. Triết Lý Thiết Kế Công Thái Học: Giải Phóng Ngón Út (Pinky Rescue)

### 1.1. Tại sao ngón út trên bàn phím truyền thống bị "quá tải"?
Trên bàn phím thông thường, ngón út có lực bấm yếu nhất nhưng phải gánh `Shift`, `Ctrl`, `Alt`, `Enter`, `Backspace`, `Tab`, `Escape` và toàn bộ ký tự đặc biệt, đồng thời bị bẻ lệch ra ngoài (Ulnar deviation) bởi row-stagger.

### 1.2. Ba nguyên tắc vàng của cộng đồng r/ErgoMechKeyboards
1. **Chuyển gánh nặng sang 2 ngón cái:** cụm 6 phím cái Corne phụ trách `L1`, `L2`, `Tab`, `Enter`, `Space`, `Repeat`(41) + số `0` trên L3.
2. **Home Row Mods (Urob Timeless, GACS):** `A S D F` / `J K L ;` = GUI/Alt/Ctrl/Shift — hai nhóm tapping-term **250ms GUI/Alt (A S L ;)** và **200ms Ctrl/Shift (D F J K)**, bilateral + `require-prior-idle-ms = 150` → gõ lướt cùng bên không bao giờ ra mod.
3. **Combos thay phím góc xa:** `J+K` = Esc · `K+L` = Bksp · `C+V` = Tab · `F+J` = CapsWord · `Q+W` = Ctrl+B · `L+;` = Del · `H+K` = `:` · `M+,` = `-` — timeout aggressive 18–35ms, chỉ Layer 0 (V5).

---

## 2. Kiến Trúc 4 Layer (tóm tắt — chi tiết tại KEYMAP_GUIDE.md)

| Layer | Cách vào | Nội dung |
|---|---|---|
| **L0 QWERTY** | mặc định | QWERTY + HRM + custom shift `!` `?` + Ditto `Ctrl+'` + **Menu** (K_APP; chuột phải ở L1-35) |
| **L1 NAV-EDIT-WM** | giữ thumb 36 | Vim nav, Win+Q/W/E/R/T, cụm EDIT, tab management, screenshot tap/hold |
| **L2 SYMBOL** | giữ thumb 37 | ký tự code, ngoặc thẳng cột, **macro `<=` `>=`**, cổng vào L3 |
| **L3 NUM-FN-BT** | L2+23 (Lock) hoặc L2+24 (One-shot) | numpad dịch phải (0 = thumb trái), F1–F12, Bluetooth (CLR = combo BT0+BT1 chống nhầm), Bootloader F12+Del |

Thumb 36/37 là **momentary thuần** (`&mo`) — 0ms trễ, không Tap Dance/Hold-Tap. L3 có đúng 3 đường thoát: **Unlock** (23, `tog_off` — chỉ tắt, an toàn cả Lock lẫn One-shot), **Cancel** (36), **Space+Exit** (40).

---

## 3. Bố Trí Vật Lý & Thiết Lập Bàn Làm Việc

* **Mở rộng bằng vai:** hai nửa tách rời thẳng hàng vai — mở lồng ngực, chống gù vai.
* **Góc xoay tự nhiên (10°–15°)** + **tenting mép trong 10°–20°** — triệt tiêu pronation.
* **Quy tắc đệm cổ tay (Hovering Hands):** nhấc nhẹ cổ tay lướt khi gõ; wrist rest chỉ để nghỉ.
* **Switch siêu nhẹ (35–40g)** cho 2 cột ngoài mỗi bên (pinky rescue).
* Đặt trục từ ngón cái trước: cái nghỉ trên `L2` (trái) / `Space` (phải) rồi xoay phím cho 4 ngón rơi thẳng hàng nghỉ.

---

## 4. Lộ Trình Luyện Gõ Khuyến Nghị

### Tuần 1: Định hình cơ học & Chinh phục Monkeytype
* Mở [monkeytype.com](https://monkeytype.com) với **Split Keyboard Extension** (repo đã nhúng layout 42 phím): nút **Split** → **Demo**.
* Luyện `docs/trainer.html` — Học trình 18 bài, gate 5 lần/bài, ∞ Endless.

### Tuần 2: Ứng dụng HRM vào Tmux & Sway
* `Ctrl + B` (Tmux prefix): giữ `D` (Ctrl) + `B`, hoặc combo `Q + W`.
* Sway: giữ 36 (L1) → `Win` thuần + mũi tên đổi focus; `Win+Shift` + mũi tên di chuyển window.
* `J + K`: về Normal mode Neovim. Count (`3dd`, `5yy`): giữ 37 → tap 24 (One-shot) → số → tự về Base.

### Tuần 3: Tăng tốc gõ cú pháp Code
* Layer Drill + Code mode trong trainer: `{} [] ()`, `_ ~ | \ + :`, macro `<=` `>=`.
* Chỉnh HRM theo ⏱ **Timing Lab** của trainer (profile snapshot, combo/HRM test output-based, advisor đổi 1 tham số/lần; vạch tham chiếu 200/250ms), không chỉnh mò.

---

## 5. Tài Liệu Tham Khảo & Liên Kết Vault
* `docs/KEYMAP_GUIDE.md` — chi tiết 4 layer + combos + workflow Tmux/Neovim/Sway.
* `docs/ERGONOMICS.md` — đặt tay, đệm kê tay, workflow nạp firmware Windows.
* `docs/ROADMAP_ZMK_BUMP.md` — blueprint bump ZMK v0.3 → main.
* [[Neovim_Tmux_AI_Workflow_2026_Obsidian]] · [[DevOps_Workflow_Misha_Obsidian]]
* [ZMK Documentation](https://zmk.dev/) — [v0.3 branch](https://v0-3-branch.zmk.dev/)
