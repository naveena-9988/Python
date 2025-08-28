# Program to collect numbers and show the five greatest in descending order

numbers = []

while True:
    user_input = input("Enter a number (or press Enter to quit): ")

    if user_input == "":  # empty string ends input
        break

    try:
        number = float(user_input)  # allow decimals too
        numbers.append(number)
    except ValueError:
        print("Invalid input, please enter a number.")

# Sort numbers in descending order
numbers.sort(reverse=True)

# Take the top 5 (or fewer if not enough numbers)
top_five = numbers[:5]

if top_five:
    print("The five greatest numbers in descending order:")
    for num in top_five:
        print(num)
else:
    print("No numbers were entered.")
