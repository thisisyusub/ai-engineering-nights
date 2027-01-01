shop = "  araz supermarket "
item = "Milk"
quantity = 4
unit_price = 1.85
paid = 10

total = quantity * unit_price
change = paid - total

print(shop.strip().upper())
print(f'{quantity} x {item} = {total:.2f} AZN')
print(f"Paid: {paid:.2f} AZN")
print(f"Change: {change:.2f} AZN")