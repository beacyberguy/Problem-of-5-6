# Problem 6
# Calculate employee bonus based on job level

last_name = input("Enter the employee's last name: ")
salary = float(input("Enter the employee's salary: $"))
job_level = int(input("Enter the employee's job level: "))

if job_level >= 10:
    bonus_rate = 0.25
elif job_level >= 5:
    bonus_rate = 0.20
else:
    bonus_rate = 0.10

bonus = salary * bonus_rate

print()
print("Employee Bonus Information")
print("--------------------------------")
print(f"{'Last Name:':18} {last_name:>14}")
print(f"{'Salary:':18} ${salary:13.2f}")
print(f"{'Job Level:':18} {job_level:14d}")
print(f"{'Bonus Rate:':18} {bonus_rate:13.2%}")
print(f"{'Bonus:':18} ${bonus:13.2f}")
