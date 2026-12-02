"""Chương trình Highlands Membership CLI."""

from tich_diem import total_points, count_big, largest, tier


SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def format_money(amount):
    """Định dạng số tiền theo dấu chấm phân tách hàng nghìn."""
    return f"{amount:,}".replace(",", ".") + "đ"


def read_integer(prompt):
    """Đọc số nguyên; trả về None nếu dữ liệu không phải số nguyên."""
    raw_value = input(prompt).strip()
    try:
        # Chỉ nhận chuỗi biểu diễn số nguyên.
        if not raw_value or raw_value in {"+", "-"}:
            return None
        return int(raw_value)
    except ValueError:
        return None


def show_menu():
    """Hiển thị menu chính."""
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def main():
    bills = SAMPLE_BILLS.copy()

    while True:
        show_menu()
        choice = read_integer("Chọn chức năng (1-5): ")

        if choice == 1:
            if not bills:
                print("Chưa có hóa đơn nào.")
            else:
                for index, amount in enumerate(bills, start=1):
                    print(f"{index}. {format_money(amount)}")

                points = total_points(bills)
                print(f"Điểm: {points} - Hạng: {tier(points)}")

        elif choice == 2:
            amount = read_integer("Số tiền hóa đơn (đồng): ")
            if amount is None or not 1000 <= amount <= 5000000:
                print("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
            else:
                bills.append(amount)
                points = total_points(bills)
                print(
                    f"Đã thêm hóa đơn {format_money(amount)}. "
                    f"Điểm mới: {points}."
                )

        elif choice == 3:
            threshold = read_integer("Ngưỡng (đồng): ")
            if threshold is None or threshold <= 0:
                print("Lỗi: Ngưỡng phải là số nguyên dương")
            else:
                number_of_bills = count_big(bills, threshold)
                print(
                    f"Có {number_of_bills} hóa đơn từ "
                    f"{format_money(threshold)} trở lên."
                )

        elif choice == 4:
            highest_bill = largest(bills)
            if highest_bill is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {format_money(highest_bill)}")

        elif choice == 5:
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
