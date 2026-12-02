"""Các hàm nghiệp vụ cho chương trình tiết kiệm tích lũy Techcombank."""


def parse_money(value):
    """Chuyển chuỗi tiền gửi thành số nguyên đồng; dữ liệu không hợp lệ phát sinh ValueError."""
    cleaned = str(value).strip().replace(".", "").replace(",", "")
    if not cleaned or not cleaned.isdigit():
        raise ValueError("Tiền gửi phải là số nguyên dương")
    amount = int(cleaned)
    if amount <= 0:
        raise ValueError("Tiền gửi phải là số nguyên dương")
    return amount


def parse_rate(value):
    """Chuyển lãi suất phần trăm/năm thành điểm cơ bản; ví dụ '6,5' thành 650."""
    cleaned = str(value).strip().replace(",", ".")
    try:
        rate_percent = float(cleaned)
    except (TypeError, ValueError):
        raise ValueError("Lãi suất phải là số không âm") from None

    if rate_percent < 0:
        raise ValueError("Lãi suất phải là số không âm")

    # Một điểm phần trăm tương ứng 100 điểm cơ bản.
    return int(round(rate_percent * 100))


def _next_balance(balance, rate_bps):
    """Tính số dư sau một tháng, dùng phép chia nguyên theo đề bài."""
    monthly_interest = balance * rate_bps // 120000
    return balance + monthly_interest


def balance_after(principal, rate_bps, months):
    """Tính số dư sau n tháng bằng đệ quy."""
    if months == 0:
        return principal

    next_amount = _next_balance(principal, rate_bps)
    return balance_after(next_amount, rate_bps, months - 1)


def months_to_reach(principal, rate_bps, target, months=0):
    """Trả số tháng để đạt mục tiêu; None nếu không tăng, -1 nếu vượt 600 tháng."""
    if principal >= target:
        return months

    # Phát hiện ngay trường hợp lãi tháng bằng 0, tránh đệ quy vô hạn.
    next_amount = _next_balance(principal, rate_bps)
    if next_amount <= principal:
        return None

    # Không tính tháng thứ 601.
    if months >= 600:
        return -1

    return months_to_reach(next_amount, rate_bps, target, months + 1)


def yearly_table(principal, rate_bps, years, year=1):
    """Trả list (năm, số dư cuối năm), không dùng vòng lặp."""
    if years == 0:
        return []

    year_end_balance = balance_after(principal, rate_bps, 12)
    current_row = (year, year_end_balance)
    remaining_rows = yearly_table(
        year_end_balance, rate_bps, years - 1, year + 1
    )
    return [current_row] + remaining_rows
