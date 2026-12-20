"""Kiểm thử tự động giao diện R05 – Biểu mẫu Checkout trên Swag Labs (Lê Hoàng Phong).

3 kịch bản:
  1. test_checkout_valid_info_reaches_overview      (TC-R05-01, TC-R05-02)
  2. test_checkout_required_field_shows_error       (TC-R05-03, TC-R05-04, TC-R05-05)
  3. test_checkout_cancel_returns_to_cart_keeps_item (TC-R05-11)

Lưu ý: khi chạy tự động, TC-R05-03 (để trống First Name) hiện đúng thông báo lỗi,
nên ca này là Pass (cần cập nhật lại kết quả chạy tay trong hồ sơ kiểm thử).
"""

import pytest
from playwright.sync_api import Page, expect

from tests.ui.pages.checkout_page import CheckoutPage
from tests.ui.pages.login_page import LoginPage


@pytest.fixture
def checkout(page: Page) -> CheckoutPage:
    """Đăng nhập standard_user, thêm Backpack, mở trang Checkout: Your Information."""
    page.set_default_timeout(60_000)  # mạng chậm: cho phép tối đa 60 giây mỗi thao tác
    page.set_default_navigation_timeout(60_000)
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    checkout_page = CheckoutPage(page)
    checkout_page.add_product_to_cart()
    checkout_page.open_checkout_form()
    expect(page).to_have_url(CheckoutPage.STEP_ONE_URL)
    return checkout_page


@pytest.mark.parametrize(
    ("case_id", "first_name", "last_name", "postal_code"),
    [
        ("TC-R05-01", "Phong", "Le", "700000"),
        ("TC-R05-02", "Hoàng Phong", "Lê", "700000"),
    ],
)
def test_checkout_valid_info_reaches_overview(
    page: Page, checkout: CheckoutPage, case_id: str, first_name: str, last_name: str, postal_code: str
) -> None:
    """Lớp hợp lệ (EP): nhập đủ 3 trường hợp lệ -> sang Overview, tổng $32.39."""
    checkout.submit(first_name, last_name, postal_code)

    expect(page).to_have_url(CheckoutPage.STEP_TWO_URL)
    expect(checkout.title).to_have_text("Checkout: Overview")
    expect(checkout.error_banner).to_have_count(0)
    expect(checkout.overview_item_names).to_have_text(["Sauce Labs Backpack"])
    expect(checkout.total_label).to_have_text("Total: $32.39")


@pytest.mark.parametrize(
    ("case_id", "first_name", "last_name", "postal_code", "expected_error"),
    [
        ("TC-R05-03", "", "Le", "700000", "Error: First Name is required"),
        ("TC-R05-04", "Phong", "", "700000", "Error: Last Name is required"),
        ("TC-R05-05", "Phong", "Le", "", "Error: Postal Code is required"),
    ],
)
def test_checkout_required_field_shows_error(
    page: Page,
    checkout: CheckoutPage,
    case_id: str,
    first_name: str,
    last_name: str,
    postal_code: str,
    expected_error: str,
) -> None:
    """Lớp không hợp lệ (EP): bỏ trống 1 trường bắt buộc -> ở lại trang và báo lỗi tương ứng."""
    checkout.submit(first_name, last_name, postal_code)

    expect(page).to_have_url(CheckoutPage.STEP_ONE_URL)
    expect(checkout.error_banner).to_be_visible()
    expect(checkout.error_banner).to_have_text(expected_error)


def test_checkout_cancel_returns_to_cart_keeps_item(page: Page, checkout: CheckoutPage) -> None:
    """Chuyển trạng thái (TC-R05-11): Cancel -> về /cart.html, giỏ vẫn còn 1 sản phẩm."""
    checkout.cancel_button.click()

    expect(page).to_have_url(CheckoutPage.CART_URL)
    expect(checkout.cart_badge).to_have_text("1")
