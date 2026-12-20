"""Xử lý giỏ hàng (Phụ trách: Nguyễn Thị Mỹ Ngân).

Mở rộng logic thêm/xóa sản phẩm, giới hạn số lượng,
trạng thái nút Add/Remove để phân tích CFG, V(G), đường cơ sở,
branch coverage và viết >= 9 unit test trong tests/unit/test_cart_logic.py.
"""


def add_to_cart(cart: list[str], item_id: str) -> list[str]:
    """Khung khởi tạo thêm sản phẩm vào giỏ hàng."""
    if not item_id or not item_id.strip():
        raise ValueError("Mã sản phẩm không hợp lệ")
    if item_id in cart:
        return list(cart)
    return [*cart, item_id]


def update_cart(
    cart: list[str],
    item_id: str,
    action: str,
    max_items: int = 6,
) -> dict:
    """Cập nhật giỏ hàng và trả về trạng thái mới (dùng cho kiểm thử hộp trắng)."""
    if not item_id or not item_id.strip():
        raise ValueError("Mã sản phẩm không hợp lệ")

    new_cart = list(cart)
    act = action.strip().lower() if action else ""

    if act == "add":
        if item_id in new_cart:
            return {"cart": new_cart, "count": len(new_cart), "button": "Remove", "status": "already_in_cart"}
        if len(new_cart) >= max_items:
            return {"cart": new_cart, "count": len(new_cart), "button": "Add to cart", "status": "cart_full"}
        new_cart.append(item_id)
        return {"cart": new_cart, "count": len(new_cart), "button": "Remove", "status": "added"}

    if act == "remove":
        if item_id not in new_cart:
            return {"cart": new_cart, "count": len(new_cart), "button": "Add to cart", "status": "not_in_cart"}
        new_cart.remove(item_id)
        return {"cart": new_cart, "count": len(new_cart), "button": "Add to cart", "status": "removed"}

    raise ValueError("Hành động không hợp lệ (chỉ nhận 'add' hoặc 'remove')")