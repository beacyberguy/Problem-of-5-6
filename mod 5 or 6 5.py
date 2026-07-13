# Problem 5
# Determine concert ticket price based on quantity

number_of_tickets = int(input("Enter the number of concert tickets: "))

if number_of_tickets >= 25:
    price_per_ticket = 50.00
elif number_of_tickets >= 10:
    price_per_ticket = 60.00
elif number_of_tickets >= 5:
    price_per_ticket = 70.00
else:
    price_per_ticket = 75.00

total_cost = number_of_tickets * price_per_ticket

print()
print("Concert Ticket Information")
print("--------------------------------")
print(f"{'Number of Tickets:':20} {number_of_tickets:10d}")
print(f"{'Price Per Ticket:':20} ${price_per_ticket:9.2f}")
print(f"{'Total Cost:':20} ${total_cost:9.2f}")
