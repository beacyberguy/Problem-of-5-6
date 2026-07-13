# Problem 2
# Determine widget price based on quantity

quantity = int(input("Enter the quantity of widgets: "))

if quantity > 10000:
    price = 10.00
elif quantity >= 5000:
    price = 20.00
else:
    price = 30.00

extended_price = quantity * price
tax = extended_price * 0.07
total = extended_price + tax

print()
print("Widget Order Information")
print("----------------------------")
print(f"{'Quantity:':18} {quantity:10d}")
print(f"{'Price Each:':18} ${price:12.2f}")
print(f"{'Extended Price:':18} ${extended_price:12.2f}")
print(f"{'Tax:':18} ${tax:12.2f}")
print(f"{'Total:':18} ${total:12.2f}")
