# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Trần Thành Đạt
- **Lớp:** CNTT5
- **Link repository:** https://github.com/tdat207/CNTT5_IT301_MiniProject01
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Windows AMD64, Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue | enqueue O(1), dequeue O(1) | vào cuối, ra đầu nhanh, không cần dời phần tử | list với pop(0) vì mỗi lần lấy đầu phải dời cả mảng O(n) |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | 2 LinkedQueue + biến đếm `_lien_tiep` | kiểm tra và dequeue O(1) | tách rõ 2 hàng, đếm đủ 3 xe ưu tiên thì gọi 1 xe thường | trộn chung 1 list rồi tìm xe ưu tiên sẽ tốn O(n) mỗi lần gọi |
| Xe rời hàng chờ (FR-07) | LinkedQueue.roi_hang | duyệt tìm và nối lại node O(n) | xóa trực tiếp node giữa/cuối không phải dịch mảng | tạo lại cả hàng đợi mới tốn O(n) bộ nhớ phụ |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | 2 LinkedStack (`_lich_su`, `_lam_lai`) | push O(1), pop O(1) | thao tác gần nhất cần lấy ra trước (vào sau ra trước) | LinkedQueue vì hàng đợi lấy cái cũ nhất chứ không lấy cái vừa làm |
| Danh sách 5 xe vừa gọi (FR-06) | deque(maxlen=5) | append O(1) | khi đủ 5 xe tự đẩy xe cũ nhất ra ngoài | list thường phải tự cắt hoặc pop(0) thủ công |
| Tính tiền theo bậc (FR-08) | Đệ quy trên list `BANG_GIA` | mỗi bậc 1 lời gọi O(m) (m là số bậc) | đúng yêu cầu không dùng vòng lặp, số bậc ít nên ngắn gọn | viết vòng lặp for (bị cấm bởi đề) |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | chỉ nối node mới vào sau tail rồi dời tail |
| LinkedQueue.dequeue | O(1) | chỉ lấy giá trị ở head rồi dời head sang head.next |
| LinkedQueue.roi_hang | O(n) | phải duyệt từ head qua tối đa n node để tìm biển số |
| LichSac.huy_lich | O(n) | tìm biển số trong `ds_lich` và `pop(vi_tri)` đều mất tối đa O(n) |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | hoàn tác lệnh huỷ phải `insert(vi_tri, bs)` vào list `ds_lich` |
| TramSac.xe_den | O(n) | phải duyệt cả hai hàng bằng `to_list()` để kiểm tra biển số trùng |
| TramSac.goi_xe | O(1) | chỉ kiểm tra biến đếm và gọi `dequeue()` ở đầu hàng |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 369.5 | 2.0 | 0.4
40000 | 1466.2 | 4.0 | 0.8
80000 | 5787.8 | 8.9 | 1.5
```

Nhận xét: khi n gấp đôi, `list.pop(0)` tăng khoảng 4 lần (từ 369.5 lên 1466.2 rồi 5787.8 ms) vì tổng thời gian lấy hết n phần tử là O(n^2). Còn `LinkedQueue` và `deque` chỉ tăng khoảng 2 lần vì mỗi lần lấy đầu đều mất O(1), tổng là O(n). Với VoltGo nên dùng `collections.deque` trong thực tế vì chạy nhanh hơn `LinkedQueue` khoảng 5-6 lần và có sẵn trong Python, còn `LinkedQueue` dùng để học hiểu cơ chế con trỏ bên dưới.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | duyệt một vòng qua từng phiên rồi cộng dồn kWh |
| ai_bo_phien_xong | Sai | O(n^2) | vừa `remove` trong vòng lặp làm bỏ sót phiên "xong" đứng liền nhau, vừa làm thay đổi `ds_phien` gốc |
| ai_dem_luot | Đúng kết quả nhưng chậm | O(n^2) | mỗi vòng tạo list `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` duyệt lại cả danh sách |
