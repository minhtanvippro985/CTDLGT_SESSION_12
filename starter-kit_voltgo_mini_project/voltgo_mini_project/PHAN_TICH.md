# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:**
- **Lớp:**
- **Link repository:**
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel Core i3-6100T @ 3.20 GHz, Windows 10, Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue` liên kết đơn | Vào/ra O(1) | Giữ FIFO, không dịch chuyển các xe còn lại | List: lấy đầu O(n) |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai hàng đợi và bộ đếm liên tiếp | Chọn/lấy xe O(1) | Ưu tiên pin thấp và giới hạn 3 xe ưu tiên liên tiếp | Một hàng chung: khó tách ưu tiên, phải tìm kiếm |
| Xe rời hàng chờ (FR-07) | Duyệt và nối lại node trong `LinkedQueue` | O(n) | Xoá đúng xe, giữ thứ tự các xe khác | Mảng/list: cần dịch phần tử |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List lịch và hai `LinkedStack` lịch sử | Thêm/hoàn tác đặt O(1); huỷ/hoàn tác huỷ O(n) | Stack khớp LIFO cho undo/redo; list giữ thứ tự lịch | Một stack không đủ quản lý hai chiều |
| Danh sách 5 xe vừa gọi (FR-06) | `deque(maxlen=5)` | Thêm O(1), tối đa 5 xe | Tự loại xe cũ nhất khi đầy | List cần tự xoá đầu |
| Tính tiền theo bậc (FR-08) | Bảng giá và đệ quy theo bậc | O(b), b là số bậc | Mỗi lời gọi xử lý một bậc; dễ mở rộng bảng | Cộng một đơn giá cho mọi kWh sai yêu cầu bậc thang |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới bằng con trỏ `tail`. |
| LinkedQueue.dequeue | O(1) | Lấy `head` và cập nhật con trỏ đầu/cuối. |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt toàn bộ hàng để tìm xe. |
| LichSac.huy_lich | O(n) | Tìm vị trí trong list và dịch các phần tử sau nó. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Chèn xe lại đúng vị trí trong list. |
| TramSac.xe_den | O(n) | Kiểm tra trùng bằng cách duyệt hai hàng đang chờ. |
| TramSac.goi_xe | O(1) | Chọn hàng theo bộ đếm rồi dequeue một xe. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list pop(0) (ms) | LinkedQueue (ms) | deque (ms)
1000 | 0.4 | 0.9 | 0.3
5000 | 3.4 | 4.6 | 2.9
10000 | 9.6 | 6.1 | 0.6
20000 | 39.4 | 6.5 | 1.2
```

Ở hai mốc lớn nhất, list tăng khoảng 4 lần khi n tăng gấp đôi, phù hợp với lấy đầu O(n) lặp n lần. `deque` tăng khoảng 2 lần, còn `LinkedQueue` gần như không đổi trong lần đo này do thời gian đo ngắn và nhiễu hệ thống; cả hai đều có thao tác lấy đầu O(1). VoltGo nên dùng `LinkedQueue` theo yêu cầu cấu trúc dữ liệu của bài, còn ứng dụng thực tế có thể chọn `deque` vì đơn giản và nhanh.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Cộng kWh của từng phiên đúng một lần. |
| ai_bo_phien_xong | Sai | O(n²) xấu nhất | Xoá phần tử ngay khi duyệt làm thay đổi list, có thể bỏ qua phiên xong liền kề và làm đổi dữ liệu gốc. |
| ai_dem_luot | Đúng | O(n²) | Đếm đúng và giữ thứ tự xuất hiện đầu tiên; mỗi lượt quét kết quả và gọi `count`. |
