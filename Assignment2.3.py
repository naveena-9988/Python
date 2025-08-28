# Program to find the smallest and largest number entered by the user

numbers = []

while True:
    user_input = input("Enter a number (or press Enter to quit): ")

    if user_input == "":  # empty string means quit
        break

    try:
        number = float(user_input)  # allow decimals too
        numbers.append(number)
    except ValueError:
        print("Invalid input, please enter a number.")

if numbers:
    print(f"Smallest number: {min(numbers)}")
    print(f"Largest number: {max(numbers)}")
else:
    print("No numbers were entered.")
