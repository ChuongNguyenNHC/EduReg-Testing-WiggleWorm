"""Hàm 1 – Xử lý giỏ hàng (Phụ trách: Nguyễn Thị Mỹ Ngân).

TODO (Ngân): Mở rộng logic thêm/xóa sản phẩm, giới hạn số lượng giỏ hàng
và trạng thái nút Add/Remove để phân tích CFG, V(G), đường cơ sở,
đạt >= 80% branch coverage và viết >= 9 unit test trong tests/unit/.
"""


def add_to_cart(cart: list[str], item_id: str) -> list[str]:
    """Khung khởi tạo thêm sản phẩm vào giỏ hàng."""
    if not item_id or not item_id.strip():
        raise ValueError("Mã sản phẩm không hợp lệ")
    if item_id in cart:
        return list(cart)
    return [*cart, item_id]
