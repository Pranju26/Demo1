def calculate_total(items):
    total = 0
    for name, price in items.items():
        print(f"- {name}: ₹{price}")
        total += price
    return total

# Dictionary of items and their prices
cart = {
    "Coffee": 150,
    "Sandwich": 220,
    "Cake": 180
}

print("Your Receipt:")
final_amount = calculate_total(cart)
print(f"\nTotal Amount: ₹{final_amount}")