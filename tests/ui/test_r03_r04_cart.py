import re
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"


def login_standard_user(page: Page) -> None:
    """Đăng nhập tài khoản chuẩn trước khi test giỏ hàng."""
    page.goto(BASE_URL)
    page.locator("[data-test='username']").fill("standard_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()
    expect(page).to_have_url(re.compile(r".*inventory\.html"))


def test_r03_add_and_remove_item_on_inventory(page: Page) -> None:
    """R03: Thêm 1 sản phẩm -> nút đổi thành Remove, badge = 1 -> Xóa -> badge ẩn."""
    login_standard_user(page)

    add_btn = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
    add_btn.click()

    # Kiểm tra nút đổi sang Remove và icon giỏ hàng hiện số 1
    remove_btn = page.locator("[data-test='remove-sauce-labs-backpack']")
    expect(remove_btn).to_be_visible()
    badge = page.locator("[data-test='shopping-cart-badge']")
    expect(badge).to_have_text("1")

    # Xóa khỏi giỏ hàng
    remove_btn.click()
    expect(add_btn).to_be_visible()
    expect(badge).to_have_count(0)


def test_r03_add_multiple_items_updates_badge(page: Page) -> None:
    """R03: Thêm 2 sản phẩm khác nhau -> badge hiển thị số 2."""
    login_standard_user(page)

    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='add-to-cart-sauce-labs-bike-light']").click()

    badge = page.locator("[data-test='shopping-cart-badge']")
    expect(badge).to_have_text("2")


def test_r04_cart_displays_added_items_and_removes(page: Page) -> None:
    """R04: Vào trang giỏ hàng thấy đúng sản phẩm đã thêm và xóa thành công."""
    login_standard_user(page)

    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='shopping-cart-link']").click()

    expect(page).to_have_url(re.compile(r".*cart\.html"))
    page.wait_for_url(re.compile(r".*cart\.html"))
    expect(page.locator(".cart_item .inventory_item_name")).to_have_text("Sauce Labs Backpack")
    # Xóa sản phẩm trong trang giỏ hàng
    page.locator("[data-test='remove-sauce-labs-backpack']").click()
    expect(page.locator(".cart_item")).to_have_count(0)