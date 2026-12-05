from app.inventory import add_stock, remove_stock, low_stock

def test_add():
    assert add_stock({}, "a", 5) == {"a": 5}

def test_remove():
    assert remove_stock({"a": 5}, "a", 2) == {"a": 3}

def test_low():
    assert low_stock({"a": 1, "b": 10}, 5) == ["a"]
