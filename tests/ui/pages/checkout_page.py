"""Page Object Model cho luồng Giỏ hàng -> Your Information (R05) -> Overview -> Complete (R06)."""

from playwright.sync_api import Locator, Page


class CheckoutPage:
    """Đóng gói biểu mẫu Checkout: Your Information của Swag Labs."""

    CART_URL = "https://www.saucedemo.com/cart.html"
    STEP_ONE_URL = "https://www.saucedemo.com/checkout-step-one.html"
    STEP_TWO_URL = "https://www.saucedemo.com/checkout-step-two.html"
    COMPLETE_URL = "https://www.saucedemo.com/checkout-complete.html"
    INVENTORY_URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.title: Locator = page.locator('[data-test="title"]')
        self.first_name_input: Locator = page.locator('[data-test="firstName"]')
        self.last_name_input: Locator = page.locator('[data-test="lastName"]')
        self.postal_code_input: Locator = page.locator('[data-test="postalCode"]')
        self.continue_button: Locator = page.locator('[data-test="continue"]')
        self.cancel_button: Locator = page.locator('[data-test="cancel"]')
        self.error_banner: Locator = page.locator('[data-test="error"]')
        self.cart_link: Locator = page.locator('[data-test="shopping-cart-link"]')
        self.cart_badge: Locator = page.locator('[data-test="shopping-cart-badge"]')
        self.checkout_button: Locator = page.locator('[data-test="checkout"]')
        self.overview_item_names: Locator = page.locator('[data-test="inventory-item-name"]')
        self.total_label: Locator = page.locator('[data-test="total-label"]')
        # R06 – trang Checkout: Overview và Checkout: Complete!
        self.overview_item_prices: Locator = page.locator('[data-test="inventory-item-price"]')
        self.subtotal_label: Locator = page.locator('[data-test="subtotal-label"]')
        self.tax_label: Locator = page.locator('[data-test="tax-label"]')
        self.finish_button: Locator = page.locator('[data-test="finish"]')
        self.complete_header: Locator = page.locator('[data-test="complete-header"]')
        self.back_home_button: Locator = page.locator('[data-test="back-to-products"]')

    def add_product_to_cart(self, product_slug: str = "sauce-labs-backpack") -> None:
        """Thêm sản phẩm ở trang Products (mặc định: Sauce Labs Backpack)."""
        self.page.locator(f'[data-test="add-to-cart-{product_slug}"]').click()

    def open_checkout_form(self) -> None:
        """Bấm biểu tượng giỏ -> Checkout để vào trang Your Information."""
        self.cart_link.click()
        self.checkout_button.click()

    def fill_information(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Nhập 3 trường (chuỗi rỗng = để trống)."""
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)

    def submit(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Nhập đủ 3 trường rồi bấm Continue."""
        self.fill_information(first_name, last_name, postal_code)
        self.continue_button.click()

    # ---------- R06: Xem lại đơn & Hoàn tất (Nguyễn Quỳnh Như) ----------

    def go_to_overview(
        self, product_slugs: list[str], first_name: str = "Nhu", last_name: str = "Nguyen", postal_code: str = "700000"
    ) -> None:
        """Thêm các sản phẩm -> giỏ -> Checkout -> nhập thông tin -> Continue (đến trang Overview)."""
        for slug in product_slugs:
            self.add_product_to_cart(slug)
        self.open_checkout_form()
        self.submit(first_name, last_name, postal_code)

    def read_money(self, label: Locator) -> float:
        """Đọc số tiền từ nhãn dạng 'Item total: $29.99' / 'Tax: $2.40' / 'Total: $32.39'."""
        return float(label.inner_text().split("$")[-1])

    def get_overview_line_prices(self) -> list[float]:
        """Giá từng dòng sản phẩm trên trang Overview."""
        return [float(p.replace("$", "")) for p in self.overview_item_prices.all_inner_texts()]

    def finish(self) -> None:
        """Bấm Finish ở trang Overview."""
        self.finish_button.click()

    def back_home(self) -> None:
        """Bấm Back Home ở trang Complete."""
        self.back_home_button.click()
