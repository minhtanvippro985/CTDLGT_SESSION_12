# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Copilot SDK trong VS Code | Không có liên kết chia sẻ | Hoàn thiện nghiệp vụ, kiểm thử và phân tích độ phức tạp Phần 2 |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | kWh `[10, 20]` cho kết quả `30` | Cộng đúng mọi phiên, không sửa danh sách. |
| ai_bo_phien_xong | Sửa | Hai phiên `xong` liên tiếp: hàm gốc bỏ sót phiên thứ hai và làm đổi list đầu vào | Xoá phần tử khi đang duyệt gây bỏ qua phần tử; bản sửa dùng lọc một lượt, O(n). |
| ai_dem_luot | Giữ | `["A", "B", "A"]` cho `[("A", 2), ("B", 1)]` | Kết quả/thứ tự đúng, nhưng O(n²); có thể tối ưu nếu dữ liệu lớn. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Lần triển khai đầu của menu chưa in trạng thái lịch sau hoàn tác. Bộ test menu với chuỗi đặt lịch → hoàn tác → xem lịch phát hiện thiếu dòng `Lịch sạc: trống`; đã bổ sung in trạng thái sau hoàn tác/làm lại và chạy lại bộ test.
