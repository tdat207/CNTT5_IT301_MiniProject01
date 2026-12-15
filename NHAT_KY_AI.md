# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity | (trực tiếp trong phiên làm việc) | Phần 2: tram_sac.py, tien_sac.py, do_hieu_nang.py, main.py, ai_thong_ke.py |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"kwh": 10}, {"kwh": 20}]` ra `30`, `[]` ra `0` | đã duyệt 1 vòng O(n) và cộng đúng tổng kWh |
| ai_bo_phien_xong | Sửa | `[{"trang_thai": "xong"}, {"trang_thai": "xong"}, {"trang_thai": "dang_sac"}]` ra còn sót 1 phiên `"xong"` và làm hỏng list gốc | lỗi `remove` trong vòng `for` làm nhảy cóc và sửa trực tiếp `ds_phien`, sửa thành tạo list mới `ket_qua` trong O(n) |
| ai_dem_luot | Loại bỏ (nếu chạy dữ liệu lớn) | 20.000 biển số chạy rất chậm | dùng `count()` lồng trong vòng `for` thành O(n^2), nhưng kết quả hàm gốc vẫn đúng theo thứ tự xuất hiện |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Khi viết `main.py` cho chức năng 9 (Tính tiền sạc), nếu chỉ dùng `int(input(...))` mà không kiểm tra `s.isdigit()` thì khi người dùng nhập chữ hoặc số âm sẽ bị văng `ValueError` hoặc tính sai cho số âm. Đã thử nhập `"abc"` và `"-5"` để kiểm chứng, sau đó sửa lại dùng `if not s.isdigit():` để báo `"Lỗi: Số kWh phải là số nguyên không âm"` và giữ vòng lặp menu chạy tiếp bình thường.
