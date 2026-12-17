"""Automated UI tests for R02 – Danh sách sản phẩm & Sắp xếp on Swag Labs (Nguyễn Hoàng Chương)."""

import re

import pytest
from playwright.sync_api import Page, expect

from tests.ui.pages.inventory_page import InventoryPage
from tests.ui.pages.login_page import LoginPage

EXPECTED_SORT_OPTIONS = [
    "Name (A to Z)",
    "Name (Z to A)",
    "Price (low to high)",
    "Price (high to low)",
]


def _login_as_standard_user(page: Page) -> InventoryPage:
    """Log in with standard_user and return an initialized InventoryPage."""
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url(InventoryPage.URL)
    return InventoryPage(page)


def test_inventory_default_display_and_sort_options(page: Page) -> None:
    """Verify 6 products, complete card info, unique images, and default A-Z sort (TC-R02-01, 02, 03)."""
    inventory_page = _login_as_standard_user(page)

    expect(inventory_page.page_title).to_have_text("Products")
    expect(inventory_page.inventory_items).to_have_count(6)
    expect(inventory_page.item_names).to_have_count(6)
    expect(inventory_page.item_descriptions).to_have_count(6)
    expect(inventory_page.item_prices).to_have_count(6)
    expect(inventory_page.add_to_cart_buttons).to_have_count(6)

    # Verify every product has a valid non-empty name, price format, and unique image
    names = inventory_page.get_product_names()
    assert all(name.strip() for name in names)
    assert names == sorted(names)

    for raw_price in inventory_page.item_prices.all_inner_texts():
        assert re.fullmatch(r"\$\d+\.\d{2}", raw_price.strip())

    image_srcs = inventory_page.get_product_image_srcs()
    assert len(image_srcs) == 6
    assert all(src != "" for src in image_srcs)
    assert len(set(image_srcs)) == 6

    # Verify sort dropdown options and default active option
    expect(inventory_page.sort_dropdown).to_have_value("az")
    expect(inventory_page.active_sort_option).to_have_text("Name (A to Z)")
    assert inventory_page.get_sort_option_labels() == EXPECTED_SORT_OPTIONS


@pytest.mark.parametrize(
    ("case_id", "sort_value", "expected_label", "sort_by", "reverse"),
    [
        ("TC-R02-04", "az", "Name (A to Z)", "name", False),
        ("TC-R02-05", "za", "Name (Z to A)", "name", True),
        ("TC-R02-06", "lohi", "Price (low to high)", "price", False),
        ("TC-R02-07", "hilo", "Price (high to low)", "price", True),
    ],
)
def test_inventory_sorting_options(
    page: Page,
    case_id: str,
    sort_value: str,
    expected_label: str,
    sort_by: str,
    reverse: bool,
) -> None:
    """Verify all 4 product sorting modes order items accurately (TC-R02-04 to TC-R02-07)."""
    inventory_page = _login_as_standard_user(page)

    inventory_page.select_sort(sort_value)
    expect(inventory_page.sort_dropdown).to_have_value(sort_value)
    expect(inventory_page.active_sort_option).to_have_text(expected_label)

    if sort_by == "name":
        names = inventory_page.get_product_names()
        assert names == sorted(names, reverse=reverse), f"{case_id}: unexpected name order {names}"
    else:
        prices = inventory_page.get_product_prices()
        assert prices == sorted(prices, reverse=reverse), f"{case_id}: unexpected price order {prices}"


def test_inventory_navigation_to_detail_and_sort_reset_on_back(page: Page) -> None:
    """Verify clicking a sorted product opens matching detail page and returning resets sort (TC-R02-08, 09)."""
    inventory_page = _login_as_standard_user(page)

    # Sort by Price (low to high) and open the cheapest product
    inventory_page.select_sort("lohi")
    expect(inventory_page.active_sort_option).to_have_text("Price (low to high)")

    first_name = inventory_page.item_names.first.inner_text()
    first_price = inventory_page.item_prices.first.inner_text()

    inventory_page.open_product_by_name(first_name)
    expect(page).to_have_url(re.compile(r"https://www\.saucedemo\.com/inventory-item\.html\?id=\d+"))
    expect(inventory_page.detail_item_name).to_have_text(first_name)
    expect(inventory_page.detail_item_price).to_have_text(first_price)

    # Return to Products page and verify navigation & default sort state
    inventory_page.back_to_products()
    expect(page).to_have_url(InventoryPage.URL)
    expect(inventory_page.inventory_items).to_have_count(6)
    expect(inventory_page.sort_dropdown).to_have_value("az")
    expect(inventory_page.active_sort_option).to_have_text("Name (A to Z)")
