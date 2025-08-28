# Program to check if a year is a leap year

# Ask the user for input
year = int(input("Enter a year: "))

# Leap year logic
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
