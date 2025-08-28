import random

# Function to roll a dice (1–6)
def roll_dice():
    return random.randint(1, 6)

# Main program
def main():
    result = 0
    while result != 6:
        result = roll_dice()
        print("You rolled:", result)

# Run the program
if __name__ == "__main__":
    main()
