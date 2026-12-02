# PHAN_TICH.md

## 1. Phân tích bài toán

### Dữ liệu và quy tắc
- `principal`: tiền gửi ban đầu, tính bằng đồng.
- `rate_bps`: lãi suất năm theo điểm cơ bản (basis points). Ví dụ 6,5%/năm tương ứng 650 điểm cơ bản.
- Lãi tháng: `balance * rate_bps // 120000`.
- Mỗi tháng nhập lãi vào gốc; tháng tiếp theo tính trên số dư mới.
- Tất cả phép tính tiền dùng số nguyên đồng.

## 2. Input/Output

| Chức năng | Input | Output |
|---|---|---|
| 1. Nhập tiền gửi và lãi suất | Tiền gửi và lãi suất %/năm | Lưu tiền gửi và lãi suất; in số tiền và lãi suất đã định dạng |
| 2. Số dư sau n tháng | Số tháng từ 1 đến 600 | Số dư sau đúng số tháng đã nhập |
| 3. Số tháng đạt mục tiêu | Số tiền mục tiêu | Số tháng nhỏ nhất để số dư đạt hoặc vượt mục tiêu |
| 4. Bảng số dư cuối mỗi năm | Số năm từ 1 đến 50 | Mỗi năm một dòng `Năm <i>: <tiền>` |
| 5. Thoát | Không có | Kết thúc chương trình |

Nếu chọn chức năng 2–4 trước khi nhập tiền gửi và lãi suất, in:
`Chưa nhập tiền gửi và lãi suất (chức năng 1).`

## 3. Các trường hợp biên

- Lãi suất 0%: lãi tháng luôn bằng 0. Nếu mục tiêu lớn hơn tiền gửi, không thể đạt; phải báo ngay `Số dư không tăng, không bao giờ đạt mục tiêu`.
- Lãi tháng bằng 0 do phép chia nguyên làm tròn xuống: số dư không tăng, cũng không thể đạt mục tiêu lớn hơn số dư hiện tại.
- Mục tiêu nhỏ hơn hoặc bằng tiền gửi: cần 0 tháng.
- Nếu sau 600 tháng vẫn chưa đạt mục tiêu: báo `Cần hơn 600 tháng để đạt mục tiêu`; không gọi tiếp tháng thứ 601.
- Số tháng phải nằm trong 1–600; số năm phải nằm trong 1–50.
- Dữ liệu tiền, lãi suất, tháng, năm hoặc menu không hợp lệ phải báo lỗi và quay lại menu. Các hàm nghiệp vụ không đọc input và không in output.

## 4. Luồng chương trình

1. Khởi tạo trạng thái chưa có tiền gửi/lãi suất.
2. Hiển thị menu và đọc lựa chọn.
3. Chức năng 1: đọc tiền gửi và lãi suất; kiểm tra dữ liệu; nếu hợp lệ thì lưu.
4. Chức năng 2: yêu cầu đã có dữ liệu; đọc số tháng hợp lệ; gọi `balance_after`.
5. Chức năng 3: yêu cầu đã có dữ liệu; đọc mục tiêu; gọi `months_to_reach`; phân biệt đã đạt, không tăng và quá 600 tháng.
6. Chức năng 4: yêu cầu đã có dữ liệu; đọc số năm hợp lệ; gọi `yearly_table`, in từng dòng kết quả.
7. Chức năng 5: in lời chào kết thúc.
8. Lựa chọn hoặc dữ liệu sai: in thông báo lỗi phù hợp và quay lại menu.

## 5. Thiết kế đệ quy

### `balance_after(principal, rate_bps, months)`
- Cơ sở: `months == 0`, trả về số dư hiện tại.
- Bước đệ quy: tính lãi tháng trên số dư hiện tại, tạo số dư mới rồi gọi lại với `months - 1`.
- Dừng: số tháng giảm 1 sau mỗi lần gọi và không âm, nên tối đa 600 bước.

### `months_to_reach(principal, rate_bps, target, months=0)`
- Cơ sở 1: `principal >= target`, trả về số tháng hiện tại (mục tiêu đã đạt, kể cả 0 tháng).
- Cơ sở 2: tính số dư tháng kế tiếp. Nếu số dư mới không lớn hơn số dư hiện tại, trả trạng thái không thể đạt.
- Cơ sở 3: nếu đã tính đủ 600 tháng mà vẫn chưa đạt, trả trạng thái quá giới hạn.
- Bước đệ quy: gọi với số dư mới và `months + 1`.
- Dừng: mỗi lần gọi tăng bộ đếm tháng; tối đa 600 lần tiến triển. Trường hợp lãi tháng bằng 0 được phát hiện trước khi gọi tiếp nên không đệ quy vô hạn.
- Hàm trả về số nguyên tháng nếu đạt; trả `None` nếu không tăng; trả `-1` nếu cần hơn 600 tháng. `main.py` chuyển hai trạng thái này thành thông báo nghiệp vụ.

### `yearly_table(principal, rate_bps, years, year=1)`
- Cơ sở: `years == 0`, trả về list rỗng.
- Bước đệ quy: tính số dư sau 12 tháng bằng `balance_after`, tạo dòng kết quả năm hiện tại, rồi gọi với số dư mới và `years - 1`.
- Dừng: số năm giảm 1 mỗi lần gọi; đầu vào tối đa 50 năm.

## 6. Độ sâu lời gọi của `months_to_reach`

Hàm chỉ tiến triển tối đa 600 tháng, vì vậy có tối đa 601 tầng nếu tính cả lời gọi ban đầu và lời gọi kiểm tra trạng thái kết thúc. Mức này thấp hơn giới hạn đệ quy mặc định thường khoảng 1.000 tầng của Python, nên tránh `RecursionError` trong hàm này. Giới hạn cũng ngăn việc tìm kiếm mục tiêu kéo dài vô hạn. Lưu ý các hàm khác có giới hạn đầu vào riêng; không nên tăng giới hạn đệ quy của Python một cách tùy tiện.
