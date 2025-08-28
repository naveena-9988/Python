import random

# Ask the user for number of dice
num_dice = int(input("How many dice do you want to roll? "))

total = 0

for i in range(num_dice):
    roll = random.randint(1, 6)  # dice roll between 1 and 6
    total += roll

print(f"The sum of {num_dice} dice rolls is: {total}")
