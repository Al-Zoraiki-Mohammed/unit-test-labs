"""Unit test for the Shop class"""

import pytest

from app.main import Product, Shop


@pytest.fixture
def sample_shop():
    return Shop(Product("Test Product", 10.0, 5))


def test_add_product(sample_shop):
    new_product = Product("New Product", 20.0)
    sample_shop.add_product(new_product)
    assert len(sample_shop.products) == 2
    assert sample_shop.products[-1] == new_product


def test_sell_product(sample_shop):
    money_before_sale = sample_shop.money
    sold_price = sample_shop.sell_product("Test Product", 2)
    assert sold_price == 20.0
    assert sample_shop.money == money_before_sale + 20.0


def test_sell_product_insufficient_quantity(sample_shop):
    with pytest.raises(ValueError):
        sample_shop.sell_product("Test Product", 10)


def test_get_product_index(sample_shop):
    assert sample_shop._get_product_index("Test Product") == 0


def test_get_product_index_nonexistent_product(sample_shop):
    assert sample_shop._get_product_index("Nonexistent Product") is None


def test_add_product_with_existing_instance(sample_shop, mocker):
    mocker.patch("app.main.Product")

    sample_shop.add_product(mocker.Mock())

    assert len(sample_shop.products) == 2


def test_add_product_with_list_of_products(sample_shop, mocker):
    mocker.patch("app.main.Product")

    sample_shop.add_product([mocker.Mock(), mocker.Mock()])

    assert len(sample_shop.products) == 2
