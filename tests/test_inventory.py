import pytest
from app.inventory import add_stock, remove_stock, low_stock, get_stock

@pytest.mark.core
def test_add_stock():
    s = {}
    add_stock(s, "apple", 10)
    assert s["apple"] == 10

@pytest.mark.core
def test_add_negative_raises():
    with pytest.raises(ValueError):
        add_stock({}, "apple", -1)

@pytest.mark.core
def test_remove_stock():
    s = {"apple": 10}
    remove_stock(s, "apple", 4)
    assert s["apple"] == 6

def test_remove_too_much_raises():
    with pytest.raises(ValueError):
        remove_stock({"apple": 2}, "apple", 5)

def test_remove_unknown_raises():
    with pytest.raises(ValueError):
        remove_stock({}, "apple", 1)

def test_low_stock():
    s = {"apple": 2, "banana": 10}
    assert low_stock(s, 5) == ["apple"]

def test_get_stock():
    assert get_stock({"apple": 3}, "apple") == 3
    assert get_stock({}, "apple") == 0