"""Các hàm xử lý điểm và lịch sử hóa đơn Highlands Coffee."""


def tier(points):
    """Trả về hạng thành viên theo tổng điểm."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"


def total_points(bills):
    """Tính tổng điểm bằng đệ quy, không làm thay đổi danh sách."""
    if not bills:
        return 0

    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm hóa đơn có giá trị lớn hơn hoặc bằng ngưỡng bằng đệ quy."""
    if not bills:
        return 0

    current_count = 1 if bills[0] >= threshold else 0
    return current_count + count_big(bills[1:], threshold)


def largest(bills):
    """Trả về hóa đơn lớn nhất; trả về None nếu danh sách rỗng."""
    if not bills:
        return None

    if len(bills) == 1:
        return bills[0]

    largest_rest = largest(bills[1:])
    if bills[0] > largest_rest:
        return bills[0]
    return largest_rest
