""" testing code for class Product"""
import pytest

from app.main import Product


@pytest.fixture
def sample_product():
    return Product("Sample Product", 15.0, 6)


def test_subtract_quantity_positive(sample_product):
    sample_product.subtract_quantity(4)
    assert sample_product.quantity == 2


def test_subtract_quantity_negative(sample_product):
    sample_product.subtract_quantity(12)
    assert sample_product.quantity == -6


def test_add_quantity_positive(sample_product):
    sample_product.add_quantity(4)
    assert sample_product.quantity == 10


def test_add_quantity_negative(sample_product):
    sample_product.add_quantity(-4)
    assert sample_product.quantity == 2


def test_change_price_positive(sample_product):
    sample_product.change_price(20.0)
    assert sample_product.price == 20.0


def test_change_price_negative(sample_product):
    sample_product.change_price(-20.0)
    assert sample_product.price == -20.0


def test_default_quantity():
    product = Product("Default Product", 25.0)
    assert product.quantity == 1


def test_negative_price():
    product = Product("Default Product", -15.0)
    assert product.price == -15.0
