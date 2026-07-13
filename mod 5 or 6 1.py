# Problem 1
# Calculate the price, tax, and total based on quantity

quantity = int(input("Enter the quantity of the item: "))

if quantity >= 1000:
    unit_price = 3.00
else:
    unit_price = 5.00

extended_price = quantity * unit_price
tax = extended_price * 0.07
total = extended_price + tax

print()
print("Order Information")
print("----------------------------")
print(f"{'Quantity:':18} {quantity:10d}")
print(f"{'Unit Price:':18} ${unit_price:9.2f}")
print(f"{'Extended Price:':18} ${extended_price:9.2f}")
print(f"{'Tax:':18} ${tax:9.2f}")
print(f"{'Total:':18} ${total:9.2f}")
