"""Page Object Model for the Swag Labs Products list & sorting page (R02)."""

from playwright.sync_api import Locator, Page


class InventoryPage:
    """Encapsulates Swag Labs /inventory.html product list, sorting, and detail navigation."""

    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.page_title: Locator = page.locator('[data-test="title"]')
        self.inventory_items: Locator = page.locator('[data-test="inventory-item"]')
        self.item_names: Locator = page.locator('[data-test="inventory-item-name"]')
        self.item_descriptions: Locator = page.locator('[data-test="inventory-item-desc"]')
        self.item_prices: Locator = page.locator('[data-test="inventory-item-price"]')
        self.item_images: Locator = page.locator('[data-test="inventory-item"] img.inventory_item_img')
        self.add_to_cart_buttons: Locator = page.locator('[data-test^="add-to-cart-"]')
        self.sort_dropdown: Locator = page.locator('[data-test="product-sort-container"]')
        self.active_sort_option: Locator = page.locator('[data-test="active-option"]')
        self.detail_item_name: Locator = page.locator(".inventory_details_name")
        self.detail_item_price: Locator = page.locator(".inventory_details_price")
        self.back_to_products_button: Locator = page.locator('[data-test="back-to-products"]')

    def select_sort(self, option_value: str) -> None:
        """Select a sort option by value ('az', 'za', 'lohi', 'hilo')."""
        self.sort_dropdown.select_option(option_value)

    def get_sort_option_labels(self) -> list[str]:
        """Return all visible option labels in the sort dropdown."""
        return self.sort_dropdown.locator("option").all_inner_texts()

    def get_product_names(self) -> list[str]:
        """Return all displayed product names in current order."""
        return self.item_names.all_inner_texts()

    def get_product_prices(self) -> list[float]:
        """Return all displayed product prices as floats in current order."""
        raw_prices = self.item_prices.all_inner_texts()
        return [float(price.replace("$", "").strip()) for price in raw_prices]

    def get_product_image_srcs(self) -> list[str]:
        """Return the src attribute for every displayed product image."""
        count = self.item_images.count()
        return [self.item_images.nth(i).get_attribute("src") or "" for i in range(count)]

    def open_product_by_name(self, product_name: str) -> None:
        """Click a product title to navigate to its detail page."""
        self.item_names.filter(has_text=product_name).first.click()

    def back_to_products(self) -> None:
        """Click the 'Back to products' button on a product detail page."""
        self.back_to_products_button.click()
