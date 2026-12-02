# PHAN_TICH.md

## 1. Phân tích bài toán

### Dữ liệu
- `bills`: danh sách số tiền hóa đơn, kiểu số nguyên, lưu theo thứ tự cũ trước – mới sau.
- Dữ liệu ban đầu: `[45000, 120000, 59000, 35000, 210000, 65000]`.
- Điểm của một hóa đơn: `amount // 10000`.
- Hạng được xác định bởi hàm `tier(points)` có sẵn:
  - Dưới 50: Thành viên
  - Từ 50: Bạc
  - Từ 100: Vàng
  - Từ 200: Kim cương

### Input/Output từng chức năng

| Chức năng | Input | Output |
|---|---|---|
| 1. Xem lịch sử và điểm | Không có | Mỗi hóa đơn một dòng theo thứ tự; tổng điểm và hạng. Nếu list rỗng: `Chưa có hóa đơn nào.` |
| 2. Thêm hóa đơn | Số nguyên từ 1.000 đến 5.000.000 | Thêm cuối list; in số tiền đã định dạng và tổng điểm mới. Nếu sai: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000` |
| 3. Đếm hóa đơn lớn | Ngưỡng là số nguyên dương | Đếm các hóa đơn `>= threshold`. Nếu sai: `Lỗi: Ngưỡng phải là số nguyên dương` |
| 4. Hóa đơn lớn nhất | Không có | In hóa đơn lớn nhất; nếu list rỗng: `Chưa có hóa đơn nào.` |
| 5. Thoát | Không có | `Cảm ơn quý khách. Hẹn gặp lại!` |

Menu chỉ chấp nhận lựa chọn là số nguyên từ 1 đến 5. Giá trị không hợp lệ in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiển thị menu và hỏi lại.

### Các trường hợp biên
- Danh sách rỗng: `total_points([]) == 0`, `count_big([], threshold) == 0`, `largest([]) is None`.
- Một hóa đơn: tổng điểm chính là `amount // 10000`; số hóa đơn lớn là 1 hoặc 0 tùy ngưỡng; hóa đơn lớn nhất là chính hóa đơn đó.
- Hóa đơn dưới 10.000đ có 0 điểm; hóa đơn đúng 10.000đ có 1 điểm.
- Số tiền không phải số nguyên hoặc ngoài đoạn 1.000–5.000.000 đều bị từ chối.
- Ngưỡng không phải số nguyên dương đều bị từ chối.
- Không thao tác sai nào làm chương trình kết thúc đột ngột.

## 2. Thiết kế luồng chương trình

1. Khởi tạo lịch sử hóa đơn từ `SAMPLE_BILLS`.
2. In tiêu đề và menu.
3. Đọc lựa chọn:
   - `1`: nếu list rỗng báo chưa có hóa đơn; nếu không, in từng hóa đơn, tính tổng điểm bằng `total_points`, sau đó gọi `tier`.
   - `2`: đọc số tiền; kiểm tra hợp lệ; nếu hợp lệ thì thêm vào cuối list và in tổng điểm mới.
   - `3`: đọc ngưỡng; kiểm tra hợp lệ; gọi `count_big` và in kết quả.
   - `4`: gọi `largest`; nếu kết quả là `None` báo list rỗng, ngược lại in số tiền lớn nhất.
   - `5`: in lời cảm ơn và kết thúc.
   - Trường hợp khác: in thông báo lựa chọn không hợp lệ và hỏi lại.

## 3. Thiết kế ba hàm đệ quy

### `total_points(bills)`
- Trường hợp cơ sở: list rỗng trả về `0`.
- Bước đệ quy: lấy điểm phần tử đầu (`bills[0] // 10000`) cộng với kết quả tính trên phần còn lại (`bills[1:]`).
- Dừng vì mỗi lần gọi, list ngắn đi một phần tử; cuối cùng list rỗng.

### `count_big(bills, threshold)`
- Trường hợp cơ sở: list rỗng trả về `0`.
- Bước đệ quy: cộng `1` nếu phần tử đầu `>= threshold`, ngược lại cộng `0`, rồi đệ quy với phần còn lại.
- Dừng vì mỗi lần gọi, list ngắn đi một phần tử.

### `largest(bills)`
- Trường hợp cơ sở: list rỗng trả về `None`; list có đúng một phần tử trả về phần tử đó.
- Bước đệ quy: tìm giá trị lớn nhất trong phần còn lại, sau đó so sánh với phần tử đầu.
- Dừng vì mỗi lần gọi, list ngắn đi một phần tử; đến list một phần tử hoặc rỗng.

### Chuỗi lời gọi `total_points([45000, 120000, 59000])`

```text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21
```

Sơ đồ lời gọi:

```text
total_points([45000, 120000, 59000])
    |
    +-- 4 + total_points([120000, 59000])
                 |
                 +-- 12 + total_points([59000])
                               |
                               +-- 5 + total_points([])
                                             |
                                             +-- 0
```

## 4. Nếu có 5.000 hóa đơn thì sao?

Các hàm đệ quy tạo một lời gọi tương ứng với từng phần tử. Với 5.000 hóa đơn, độ sâu lời gọi có thể xấp xỉ 5.000. Python có giới hạn độ sâu đệ quy mặc định (thường khoảng 1.000), nên chương trình có thể phát sinh `RecursionError` trước khi xử lý hết danh sách. Ngoài ra, dùng `bills[1:]` tạo list con ở mỗi lần gọi, gây thêm chi phí thời gian và bộ nhớ. Trong bài tập này vẫn phải dùng đệ quy theo yêu cầu; trong ứng dụng thực tế nên cân nhắc vòng lặp hoặc cách xử lý không đệ quy cho danh sách lớn.
