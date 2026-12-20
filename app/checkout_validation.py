"""Hàm 2 – Kiểm tra dữ liệu biểu mẫu Checkout (Phụ trách: Lê Hoàng Phong).

Quy tắc nghiệp vụ (đặc tả giả định R05, thống nhất với các ca TC-R05-xx):
  - First Name, Last Name: bắt buộc, sau khi cắt khoảng trắng đầu/cuối phải dài 1–50 ký tự.
  - Postal Code: bắt buộc, sau khi cắt khoảng trắng đầu/cuối phải gồm đúng 6 chữ số 0–9.
  - Kiểm tra theo thứ tự First Name -> Last Name -> Postal Code; gặp lỗi đầu tiên thì dừng.

Đồ thị luồng điều khiển (CFG) – đánh số nút theo mã nguồn:
  N1 : chuẩn hóa 3 chuỗi đầu vào (None -> "", strip)
  N2 : if not first
  N3 : return lỗi "First Name is required"
  N4 : if len(first) > MAX_NAME_LENGTH
  N5 : return lỗi "First Name ... 1-50"
  N6 : if not last
  N7 : return lỗi "Last Name is required"
  N8 : if len(last) > MAX_NAME_LENGTH
  N9 : return lỗi "Last Name ... 1-50"
  N10: if not postal
  N11: return lỗi "Postal Code is required"
  N12: if not POSTAL_PATTERN.fullmatch(postal)
  N13: return lỗi "Postal Code ... 6 digits"
  N14: return (True, "OK")
V(G) = 6 nút quyết định + 1 = 7 (xem docs/PhanTich_HopTrang_Ham2_Phong.md).
"""

import re

MAX_NAME_LENGTH = 50
POSTAL_PATTERN = re.compile(r"[0-9]{6}")

ERR_FIRST_REQUIRED = "Error: First Name is required"
ERR_FIRST_LENGTH = "Error: First Name must be 1-50 characters"
ERR_LAST_REQUIRED = "Error: Last Name is required"
ERR_LAST_LENGTH = "Error: Last Name must be 1-50 characters"
ERR_POSTAL_REQUIRED = "Error: Postal Code is required"
ERR_POSTAL_FORMAT = "Error: Postal Code must be exactly 6 digits"


def validate_checkout_info(
    first_name: str | None, last_name: str | None, postal_code: str | None
) -> tuple[bool, str]:
    """Kiểm tra dữ liệu biểu mẫu Checkout (R05); trả về (hợp_lệ, thông_báo)."""
    first = (first_name or "").strip()
    last = (last_name or "").strip()
    postal = (postal_code or "").strip()

    if not first:
        return False, ERR_FIRST_REQUIRED
    if len(first) > MAX_NAME_LENGTH:
        return False, ERR_FIRST_LENGTH
    if not last:
        return False, ERR_LAST_REQUIRED
    if len(last) > MAX_NAME_LENGTH:
        return False, ERR_LAST_LENGTH
    if not postal:
        return False, ERR_POSTAL_REQUIRED
    if not POSTAL_PATTERN.fullmatch(postal):
        return False, ERR_POSTAL_FORMAT
    return True, "OK"
