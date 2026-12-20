"""Kiểm thử tự động giao diện R06 – Xem lại đơn & Hoàn tất Checkout (Nguyễn Quỳnh Như).

2 kịch bản:
  1. test_r06_overview_totals_match_tax_rule  (TC-R06-02, TC-R06-03, TC-R06-12) – Item total/Tax/Total
  2. test_r06_finish_then_back_home            (TC-R06-05, TC-R06-06) – chuyển T6 -> T7

Kết quả mong đợi của tiền được tính bằng Hàm 3 (app/order_pricing.py) để đối chiếu
giữa đặc tả (hộp trắng) và giao diện thật.
"""

import pytest
from playwright.sync_api import Page, expect

from app.order_pricing import calculate_order_total
from tests.ui.pages.checkout_page import CheckoutPage
from tests.ui.pages.login_page import LoginPage


@pytest.fixture
def checkout(page: Page) -> CheckoutPage:
    """Đăng nhập standard_user và trả về Page Object của luồng Checkout."""
    page.set_default_timeout(60_000)
    page.set_default_navigation_timeout(60_000)
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url(CheckoutPage.INVENTORY_URL)
    return CheckoutPage(page)


@pytest.mark.parametrize(
    ("case_id", "product_slugs", "expected"),
    [
        ("TC-R06-03", ["sauce-labs-backpack"], (29.99, 2.40, 32.39)),
        (
            "TC-R06-02",
            ["sauce-labs-backpack", "sauce-labs-bike-light", "sauce-labs-bolt-t-shirt"],
            (55.97, 4.48, 60.45),
        ),
        ("TC-R06-12", ["sauce-labs-bolt-t-shirt", "sauce-labs-onesie"], (23.98, 1.92, 25.90)),
    ],
)
def test_r06_overview_totals_match_tax_rule(
    page: Page, checkout: CheckoutPage, case_id: str, product_slugs: list[str], expected: tuple[float, float, float]
) -> None:
    """Trang Overview: Item total = tổng giá dòng; Tax = 8% làm tròn 2 chữ số; Total = Item total + Tax."""
    checkout.go_to_overview(product_slugs)

    expect(page).to_have_url(CheckoutPage.STEP_TWO_URL)
    expect(checkout.title).to_have_text("Checkout: Overview")
    expect(checkout.overview_item_names).to_have_count(len(product_slugs))

    line_prices = checkout.get_overview_line_prices()
    assert calculate_order_total(line_prices) == expected, f"{case_id}: Hàm 3 tính khác dữ liệu mong đợi"

    item_total, tax, total = expected
    assert checkout.read_money(checkout.subtotal_label) == item_total
    assert checkout.read_money(checkout.tax_label) == tax
    assert checkout.read_money(checkout.total_label) == total


def test_r06_finish_then_back_home(page: Page, checkout: CheckoutPage) -> None:
    """T6 (Finish: S2 -> S3, xóa giỏ) rồi T7 (Back Home: S3 -> S4, giỏ trống)."""
    checkout.go_to_overview(["sauce-labs-backpack"])
    expect(checkout.cart_badge).to_have_text("1")

    checkout.finish()
    expect(page).to_have_url(CheckoutPage.COMPLETE_URL)
    expect(checkout.title).to_have_text("Checkout: Complete!")
    expect(checkout.complete_header).to_have_text("Thank you for your order!")
    expect(checkout.cart_badge).to_have_count(0)

    checkout.back_home()
    expect(page).to_have_url(CheckoutPage.INVENTORY_URL)
    expect(checkout.cart_badge).to_have_count(0)
    expect(page.locator('[data-test^="remove-"]')).to_have_count(0)
    expect(page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')).to_be_visible()
