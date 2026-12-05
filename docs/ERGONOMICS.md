# 🧘 Ergonomics — Đặt tay, tư thế & sức khỏe khi dùng Corne 42-key

> Tổng hợp từ quá trình tinh chỉnh keymap: cách đặt 2 nửa phím, giải quyết mỏi ngón út/ngón cái, và quy tắc dùng đệm kê tay.

---

## 1. Vị trí đặt hai nửa Corne trên bàn

- **Đặt theo khung xương tự nhiên:** Thả lỏng vai, gập khuỷu tay 90°–100° hướng thẳng về trước; tay rơi xuống đâu thì đặt hai nửa phím ở đó (rộng bằng vai, cách nhau ~20–30 cm).
- **Xoay góc hướng vào trong (Inward Angle):** Xoay nhẹ cạnh trên của hai nửa phím chụm vào giữa bàn sao cho **cẳng tay – cổ tay – ngón giữa nằm trên một đường thẳng**, tránh bẻ gập cổ tay sang ngang.
- **Không dựng dốc lên phía trước:** Gập hết chân chống cao ở cạnh trên — giữ phím **nằm phẳng** hoặc nghiêng nhẹ hướng ngược (*negative tilt / tenting* 5°–15° hướng lên giữa).

## 2. Giải quyết xung đột giữa Ngón út và Ngón cái

### Nguyên nhân gây khó chịu

Trên bàn phím thường, bạn quen **rướn hoặc xoay cả bàn tay** khi gõ cột ngón út (`Q A Z`). Trên Corne cột thẳng (*columnar stagger*), nếu **dán chặt cườm tay đứng im** rồi bắt riêng ngón út co/duỗi thẳng lên xuống, gân ngón út sẽ bị căng tức; đồng thời nếu **khép ngón cái quá sâu** vào lòng bàn tay, cơ gò cái sẽ mỏi.

### Khắc phục bằng tư thế

1. **Đặt trục từ ngón cái trước:** Đặt ngón cái nghỉ tự nhiên trên **nút thumb giữa** (trái: `L2` / phải: `Space`), sau đó mới xoay góc nửa bàn phím sao cho 4 ngón còn lại rơi thẳng xuống hàng nghỉ (`A S D F` / `J K L ;`).
2. **Kỹ thuật "Trượt nhẹ" (Glide / Unweighting):** Đừng đóng đinh cườm tay một chỗ, cũng đỡ gồng nâng cổ tay cao. Giữ trọng lượng cánh tay qua vai (chỉnh ghế cao hơn mặt bàn một chút), để cườm tay **lướt hờ trên mặt bàn/đệm** — sẵn sàng trượt nhẹ lên trước ~0.5–1 cm mỗi khi ngón út với tới `Q` hoặc `P`.

### Khắc phục bằng phần cứng & keymap

- **Switch siêu nhẹ (35g–40g)** riêng cho **2 cột ngoài cùng** mỗi bên — lực ngón út yếu hơn các ngón khác khoảng một nửa.
- **Ưu tiên combos ở hàng nghỉ** — keymap hiện tại đã chuẩn hóa theo hướng này:
  - `J+K` = Esc · `K+L` = Backspace · `L+;` = Delete · `H+K` = `:` · `M+,` = `-` · `C+V` = Tab (V5: timeout 18–35ms, chỉ Layer 0 — Ctrl+Backspace dùng L1: Ctrl 15 + Bksp 39)
  - Không phải vươn ngón út ngang ra cột ngoài cho các thao tác sửa văn bản.
- Bàn tay nhỏ thấy nút thumb giữa hơi sâu? Có thể dời nút giữ layer chính ra **thumb ngoài cùng** — nhưng nhớ rule: **chord luôn dùng 2 ngón khác nhau** (đã loại H+J, I+K vì cùng ngón).

## 3. Quy tắc dùng Đệm kê tay (Palm Rest)

- Tựa vào **cườm tay (gốc lòng bàn tay)** — ❌ **tuyệt đối không tì lên ống cổ tay** (nơi đi dây thần kinh, ép lâu gây tê).
- Vai trò thực sự của đệm:
  1. **Nghỉ ngơi** giữa các quãng dừng suy nghĩ/đọc code
  2. **Mốc định vị không gian** khi đặt tay lại lên phím
  3. **Giữ thẳng cổ tay** nếu dùng switch cao (Cherry MX) hoặc có tenting
- ⚠️ Nếu dùng **switch mỏng (Kailh Choc)** đặt phẳng trên bàn → **không cần** mua thêm đệm kê tay.

---

## ⚡ Phụ lục: Workflow nạp firmware đã kiểm chứng (Windows)

```powershell
# 1. Tải 2 artifact từ GitHub Actions (Actions → run mới nhất → Artifacts), giải nén
# 2. Vào bootloader: bấm ĐÚP nút RST vật lý trên nice!nano (đèn xanh dương nhấp nháy)
#    — hoặc giữ Layer 3 rồi bấm 2 phím góc trên trái & phải (combo Bootloader, chỉ với firmware mới)
# 3. Copy file .uf2 vào ổ NICENANO (E: — đổi ký tự ổ theo máy):
Copy-Item "C:\Users\Admin\Downloads\firmware\corne_left_studio.uf2"  "E:\" -Force   # bên TRÁI
Copy-Item "C:\Users\Admin\Downloads\firmware\corne_right_studio.uf2" "E:\" -Force   # bên PHẢI (đổi cáp sang bên phải trước)
# Ổ tự ngắt = nạp xong. Lặp lại cho bên còn lại.
```

> ⚠️ Mỗi nửa là mạch độc lập — phải nạp riêng từng bên, cáp cắm vào bên nào thì nạp bên đó.
> Sau khi nạp: bật nguồn, để 2 nửa cạnh nhau tự ghép BLE, pair lại Bluetooth với máy nếu cần.
