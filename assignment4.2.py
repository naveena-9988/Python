import random

# Function to roll a dice with given number of sides
def roll_dice(sides):
    return random.randint(1, sides)

# Main program
def main():
    # Ask the user for number of sides
    sides = int(input("Enter the number of sides on the dice: "))

    result = 0
    while result != sides:
        result = roll_dice(sides)
        print("You rolled:", result)

if __name__ == "__main__":
    main()
