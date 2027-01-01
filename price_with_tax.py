TAX_RATE = 0.17

def calculate_price_with_tax(unit_price, quantity):
    subtotal = unit_price * quantity
    return subtotal + subtotal * TAX_RATE

print(calculate_price_with_tax(100, 2))