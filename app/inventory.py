def add_stock(stock, item, qty):
    if qty < 0:
        raise ValueError("Quantity cannot be negative")
    stock[item] = stock.get(item, 0) + qty
    return stock

def remove_stock(stock, item, qty):
    if qty < 0:
        raise ValueError("Quantity cannot be negative")
    if item not in stock:
        raise ValueError(f"Unknown item: {item}")
    if qty > stock[item]:
        raise ValueError("Not enough stock")
    stock[item] -= qty
    return stock

def low_stock(stock, threshold=5):
    return [item for item, qty in stock.items() if qty < threshold]

def get_stock(stock, item):
    return stock.get(item, 0)