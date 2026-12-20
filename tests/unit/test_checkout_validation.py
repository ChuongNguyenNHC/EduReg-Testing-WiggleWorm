"""Unit test hộp trắng cho Hàm 2 – validate_checkout_info (Lê Hoàng Phong).

8 ca: 7 ca ứng với 7 đường cơ sở độc lập (V(G) = 7) + 1 ca biên (EP/BVA).
Chạy: python -m pytest tests/unit/test_checkout_validation.py --cov=app.checkout_validation --cov-branch
"""

from app.checkout_validation import (
    ERR_FIRST_LENGTH,
    ERR_FIRST_REQUIRED,
    ERR_LAST_LENGTH,
    ERR_LAST_REQUIRED,
    ERR_POSTAL_FORMAT,
    ERR_POSTAL_REQUIRED,
    validate_checkout_info,
)


def test_p1_valid_input_returns_ok() -> None:
    """P1 (N1->N2->N4->N6->N8->N10->N12->N14): dữ liệu hợp lệ -> (True, 'OK')."""
    assert validate_checkout_info("Phong", "Le", "700000") == (True, "OK")


def test_p2_empty_first_name() -> None:
    """P2 (...N2->N3): First Name rỗng -> báo bắt buộc (tương ứng TC-R05-03)."""
    assert validate_checkout_info("", "Le", "700000") == (False, ERR_FIRST_REQUIRED)


def test_p3_first_name_over_50_chars() -> None:
    """P3 (...N4->N5): First Name 51 ký tự -> báo độ dài (TC-R05-10)."""
    assert validate_checkout_info("a" * 51, "Le", "700000") == (False, ERR_FIRST_LENGTH)


def test_p4_whitespace_only_last_name() -> None:
    """P4 (...N6->N7): Last Name chỉ có khoảng trắng -> coi như rỗng (TC-R05-04)."""
    assert validate_checkout_info("Phong", "   ", "700000") == (False, ERR_LAST_REQUIRED)


def test_p5_last_name_over_50_chars() -> None:
    """P5 (...N8->N9): Last Name 51 ký tự -> báo độ dài."""
    assert validate_checkout_info("Phong", "b" * 51, "700000") == (False, ERR_LAST_LENGTH)


def test_p6_missing_postal_code() -> None:
    """P6 (...N10->N11): Postal Code None/rỗng -> báo bắt buộc (TC-R05-05)."""
    assert validate_checkout_info("Phong", "Le", None) == (False, ERR_POSTAL_REQUIRED)


def test_p7_postal_code_wrong_format() -> None:
    """P7 (...N12->N13): chữ cái, 5 hoặc 7 chữ số đều bị từ chối (TC-R05-06, 07, 08)."""
    for bad_postal in ("abcdef", "70000", "7000000"):
        assert validate_checkout_info("Phong", "Le", bad_postal) == (False, ERR_POSTAL_FORMAT)


def test_boundary_values_and_trimming_are_accepted() -> None:
    """Biên hợp lệ: tên 1 và 50 ký tự, mã '000000', có dấu cách thừa đầu/cuối (TC-R05-09)."""
    assert validate_checkout_info("A", "b" * 50, "000000") == (True, "OK")
    assert validate_checkout_info("a" * 50, "B", " 700000 ") == (True, "OK")
