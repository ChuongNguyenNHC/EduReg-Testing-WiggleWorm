"""Unit test hộp trắng cho Hàm 3 – calculate_order_total (Nguyễn Quỳnh Như).

11 ca: 7 ca ứng với 7 đường cơ sở độc lập (V(G) = 7) + 4 ca biên/làm tròn (EP/BVA).
Chạy: python -m pytest tests/unit/test_order_pricing.py --cov=app.order_pricing --cov-branch --cov-report=term-missing
"""

import re

import pytest

from app.order_pricing import (
    ERR_EMPTY_CART,
    ERR_INVALID_STATUS,
    ERR_NEGATIVE_PRICE,
    ERR_NEGATIVE_TAX,
    ERR_PRICE_NOT_NUMBER,
    calculate_order_total,
)


def test_p1_single_item_backpack() -> None:
    """P1 (N1-N3-N5-N7-N8-N9-N11-N13-N8-N14): 1 sản phẩm 29.99 -> Tax 2.3992 làm tròn 2.40 (TC-R06-03)."""
    assert calculate_order_total([29.99]) == (29.99, 2.40, 32.39)


@pytest.mark.parametrize("empty_cart", [[], None])
def test_p2_empty_cart_raises(empty_cart: list[float] | None) -> None:
    """P2 (N1-N2): giỏ rỗng hoặc None -> ValueError 'Giỏ hàng trống' (TC-R06-08)."""
    with pytest.raises(ValueError, match=ERR_EMPTY_CART):
        calculate_order_total(empty_cart)


@pytest.mark.parametrize("status", ["CART", "INFORMATION", "COMPLETE", "overview"])
def test_p3_wrong_order_status_raises(status: str) -> None:
    """P3 (N1-N3-N4): ngoài trạng thái OVERVIEW (kể cả viết thường) -> từ chối tính tiền."""
    with pytest.raises(ValueError, match=re.escape(ERR_INVALID_STATUS)):
        calculate_order_total([29.99], order_status=status)


def test_p4_negative_tax_rate_raises() -> None:
    """P4 (N1-N3-N5-N6): thuế suất âm -> ValueError."""
    with pytest.raises(ValueError, match=ERR_NEGATIVE_TAX):
        calculate_order_total([29.99], tax_rate=-0.08)


@pytest.mark.parametrize("bad_price", ["29.99", None, True])
def test_p5_price_not_number_raises(bad_price: object) -> None:
    """P5 (...N8-N9-N10): giá là chuỗi, None hoặc bool -> TypeError."""
    with pytest.raises(TypeError, match=ERR_PRICE_NOT_NUMBER):
        calculate_order_total([9.99, bad_price])  # type: ignore[list-item]


def test_p6_negative_price_raises() -> None:
    """P6 (...N9-N11-N12): giá âm -> ValueError (BVA: -0.01 ngay dưới biên 0)."""
    with pytest.raises(ValueError, match=ERR_NEGATIVE_PRICE):
        calculate_order_total([29.99, -0.01])


def test_p7_multiple_items_loop_three_times() -> None:
    """P7 (vòng lặp 3 lần): Backpack + Bike Light + Bolt T-Shirt (TC-R06-02)."""
    assert calculate_order_total([29.99, 9.99, 15.99]) == (55.97, 4.48, 60.45)


def test_rounding_down_case() -> None:
    """BVA làm tròn xuống: 15.99 + 7.99 = 23.98 -> Tax 1.9184 -> 1.92 (TC-R06-12)."""
    assert calculate_order_total([15.99, 7.99]) == (23.98, 1.92, 25.90)


def test_highest_price_and_full_catalog() -> None:
    """Biên trên của giá 49.99 -> Tax 4.00 (TC-R06-04); đủ 6 sản phẩm -> 129.94 / 10.40 / 140.34."""
    assert calculate_order_total([49.99]) == (49.99, 4.00, 53.99)
    assert calculate_order_total([29.99, 9.99, 15.99, 49.99, 7.99, 15.99]) == (129.94, 10.40, 140.34)


def test_zero_price_and_zero_tax_boundaries() -> None:
    """Biên dưới hợp lệ: giá 0 và thuế suất 0 được chấp nhận."""
    assert calculate_order_total([0]) == (0.0, 0.0, 0.0)
    assert calculate_order_total([10, 5.5], tax_rate=0) == (15.5, 0.0, 15.5)


def test_round_half_up_not_bankers_rounding() -> None:
    """Làm tròn 'nửa lên': 26.75 x 10% = 2.675 -> 2.68 (round() của Python có thể cho 2.67)."""
    assert calculate_order_total([26.75], tax_rate=0.10) == (26.75, 2.68, 29.43)
