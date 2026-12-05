def add_stock(stock, item, qty):
    if qty < 0:
        raise ValueError("qty cannot be negative")
    stock[item] = stock.get(item, 0) + qty
    return stock

def remove_stock(stock, item, qty):
    if qty < 0:
        raise ValueError("qty cannot be negative")
    if stock.get(item, 0) < qty:
        raise ValueError("Not enough stock")
    stock[item] -= qty
    return stock

def low_stock(stock, threshold):
    return [item for item, qty in stock.items() if qty < threshold]
