# Problem 3
# Determine unit cost based on the part number

part_number = input("Enter the part number: ")
quantity = int(input("Enter the quantity: "))

if part_number == "10" or part_number == "55":
    unit_cost = 1.00
elif part_number == "99":
    unit_cost = 2.00
elif part_number == "80" or part_number == "70":
    unit_cost = 3.00
else:
    unit_cost = 5.00

total_cost = quantity * unit_cost

print()
print("Part Order Information")
print("----------------------------")
print(f"{'Part Number:':18} {part_number:>10}")
print(f"{'Quantity:':18} {quantity:10d}")
print(f"{'Unit Cost:':18} ${unit_cost:9.2f}")
print(f"{'Total Cost:':18} ${total_cost:9.2f}")
