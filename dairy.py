import sys

quantity = float(sys.argv[1])
price = float(sys.argv[2])

total = quantity * price

print("Milk Quantity:", quantity)
print("Price Per Litre:", price)
print("Total Payment:", total)