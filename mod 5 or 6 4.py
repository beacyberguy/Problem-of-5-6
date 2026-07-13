# Problem 4
# Determine the CD interest rate

principal = float(input("Enter the principal amount of the CD: $"))
years = int(input("Enter the years to maturity: "))

if principal > 100000 and years == 5:
    interest_rate = 0.06
elif principal >= 50000 and principal <= 100000 and years == 10:
    interest_rate = 0.05
elif principal >= 50000 and principal <= 100000 and years == 5:
    interest_rate = 0.04
else:
    interest_rate = 0.02

first_year_interest = principal * interest_rate

print()
print("CD Information")
print("----------------------------")
print(f"{'Principal:':18} ${principal:12.2f}")
print(f"{'Years:':18} {years:13d}")
print(f"{'Interest Rate:':18} {interest_rate:12.2%}")
print(f"{'First-Year Interest:':18} ${first_year_interest:12.2f}")
