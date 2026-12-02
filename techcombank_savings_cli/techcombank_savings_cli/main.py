"""Giao diện dòng lệnh Techcombank Savings CLI."""

from tiet_kiem import (
    parse_money,
    parse_rate,
    balance_after,
    months_to_reach,
    yearly_table,
)


def format_money(amount):
    """Định dạng tiền đồng có dấu chấm phân tách hàng nghìn."""
    return f"{amount:,}".replace(",", ".") + "đ"


def show_menu():
    """In menu chính."""
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_positive_integer(prompt, error_message, minimum=1, maximum=None):
    """Đọc số nguyên trong khoảng cho phép; trả None khi dữ liệu sai."""
    raw_value = input(prompt).strip()
    try:
        if not raw_value or raw_value in {"+", "-"}:
            raise ValueError
        number = int(raw_value)
    except ValueError:
        print(f"Lỗi: {error_message}")
        return None

    if number < minimum or (maximum is not None and number > maximum):
        print(f"Lỗi: {error_message}")
        return None
    return number


def main():
    principal = None
    rate_bps = None

    while True:
        show_menu()
        choice_text = input("Chọn chức năng (1-5): ").strip()

        try:
            choice = int(choice_text)
        except ValueError:
            print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == 1:
            try:
                money_text = input("Tiền gửi (đồng): ")
                new_principal = parse_money(money_text)
                rate_text = input("Lãi suất (%/năm): ")
                new_rate_bps = parse_rate(rate_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue

            principal = new_principal
            rate_bps = new_rate_bps
            rate_percent = rate_bps / 100
            print(
                f"Đã lưu: gửi {format_money(principal)}, "
                f"lãi {rate_percent:.2f}%/năm."
            )

        elif choice in (2, 3, 4):
            if principal is None or rate_bps is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue

            if choice == 2:
                months = read_positive_integer(
                    "Số tháng: ",
                    "Số tháng phải là số nguyên từ 1 đến 600",
                    1,
                    600,
                )
                if months is None:
                    continue
                result = balance_after(principal, rate_bps, months)
                print(f"Sau {months} tháng: {format_money(result)}")

            elif choice == 3:
                target = read_positive_integer(
                    "Số tiền mục tiêu (đồng): ",
                    "Mục tiêu phải là số nguyên dương",
                )
                if target is None:
                    continue

                result = months_to_reach(principal, rate_bps, target)
                if result is None:
                    print("Số dư không tăng, không bao giờ đạt mục tiêu")
                elif result == -1:
                    print("Cần hơn 600 tháng để đạt mục tiêu")
                else:
                    print(f"Cần {result} tháng để đạt {format_money(target)}.")

            else:
                years = read_positive_integer(
                    "Số năm: ",
                    "Số năm phải là số nguyên từ 1 đến 50",
                    1,
                    50,
                )
                if years is None:
                    continue

                rows = yearly_table(principal, rate_bps, years)
                for year_number, amount in rows:
                    print(f"Năm {year_number}: {format_money(amount)}")

        elif choice == 5:
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
