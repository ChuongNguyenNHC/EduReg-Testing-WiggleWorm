import pytest
from app.cart_logic import add_to_cart, update_cart


# --- Test hàm khung add_to_cart ---
def test_add_to_cart_valid_new_item():
    assert add_to_cart([], "backpack") == ["backpack"]


def test_add_to_cart_duplicate_item():
    assert add_to_cart(["backpack"], "backpack") == ["backpack"]


def test_add_to_cart_invalid_id():
    with pytest.raises(ValueError, match="Mã sản phẩm không hợp lệ"):
        add_to_cart([], "   ")


# --- Test hàm mở rộng update_cart (bao phủ 100% nhánh) ---
def test_update_cart_invalid_item_id():
    with pytest.raises(ValueError, match="Mã sản phẩm không hợp lệ"):
        update_cart([], "", "add")


def test_update_cart_add_new_item():
    res = update_cart([], "backpack", "add")
    assert res == {"cart": ["backpack"], "count": 1, "button": "Remove", "status": "added"}


def test_update_cart_add_already_in_cart():
    res = update_cart(["backpack"], "backpack", "add")
    assert res == {"cart": ["backpack"], "count": 1, "button": "Remove", "status": "already_in_cart"}


def test_update_cart_add_when_full():
    full_cart = [f"item-{i}" for i in range(6)]
    res = update_cart(full_cart, "item-7", "add", max_items=6)
    assert res["status"] == "cart_full"
    assert res["count"] == 6
    assert res["button"] == "Add to cart"


def test_update_cart_remove_existing_item():
    res = update_cart(["backpack", "bike-light"], "backpack", "remove")
    assert res == {"cart": ["bike-light"], "count": 1, "button": "Add to cart", "status": "removed"}


def test_update_cart_remove_not_in_cart():
    res = update_cart(["bike-light"], "backpack", "remove")
    assert res == {"cart": ["bike-light"], "count": 1, "button": "Add to cart", "status": "not_in_cart"}


def test_update_cart_invalid_action():
    with pytest.raises(ValueError, match="Hành động không hợp lệ"):
        update_cart([], "backpack", "clear")