"""Smoke tests khởi tạo cho 3 hàm mô phỏng (Ngân, Phong, Như bổ sung unit test chi tiết)."""

from app.cart_logic import add_to_cart
from app.checkout_validation import validate_checkout_info
from app.order_pricing import calculate_order_total


def test_cart_smoke() -> None:
    assert add_to_cart([], "sauce-labs-backpack") == ["sauce-labs-backpack"]


def test_checkout_validation_smoke() -> None:
    assert validate_checkout_info("Dai", "Nguyen", "700000") == (True, "OK")


def test_order_pricing_smoke() -> None:
    assert calculate_order_total([29.99]) == (29.99, 2.40, 32.39)
