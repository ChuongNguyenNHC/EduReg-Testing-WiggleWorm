"""Hàm 2 – Kiểm tra dữ liệu biểu mẫu Checkout (Phụ trách: Lê Hoàng Phong).

TODO (Phong): Mở rộng đầy đủ các quy tắc kiểm tra EP/BVA cho First Name,
Last Name và Postal Code để phân tích CFG, V(G), đường cơ sở,
đạt >= 80% branch coverage và viết >= 8 unit test trong tests/unit/.
"""


def validate_checkout_info(first_name: str, last_name: str, postal_code: str) -> tuple[bool, str]:
    """Khung khởi tạo kiểm tra dữ liệu đầu vào biểu mẫu Checkout (R05)."""
    if not first_name or not first_name.strip():
        return False, "Error: First Name is required"
    if not last_name or not last_name.strip():
        return False, "Error: Last Name is required"
    if not postal_code or not postal_code.strip():
        return False, "Error: Postal Code is required"
    return True, "OK"
