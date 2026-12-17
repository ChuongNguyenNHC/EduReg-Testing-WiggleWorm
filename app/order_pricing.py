"""Hàm 3 – Tính thuế 8% & tổng đơn hàng (Phụ trách: Nguyễn Quỳnh Như).

TODO (Như): Bổ sung quy tắc kiểm tra giỏ hàng rỗng, làm tròn 2 chữ số thập phân
và duyệt trạng thái đơn hàng để phân tích CFG, V(G), đường cơ sở,
đạt >= 80% branch coverage và viết >= 8 unit test trong tests/unit/.
"""


def calculate_order_total(prices: list[float], tax_rate: float = 0.08) -> tuple[float, float, float]:
    """Khung khởi tạo tính Item total, Tax (8%) và Total (R06)."""
    if not prices:
        raise ValueError("Giỏ hàng trống")
    subtotal = round(sum(prices), 2)
    tax = round(subtotal * tax_rate, 2)
    total = round(subtotal + tax, 2)
    return subtotal, tax, total
