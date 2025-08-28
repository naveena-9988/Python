# Function to remove odd numbers from a list
def remove_odds(numbers):
    return [n for n in numbers if n % 2 == 0]


# Main program
def main():
    # Example list of integers
    my_numbers = [3, 7, 10, -2, 5, 8, 11, 14]

    # Call the function
    even_numbers = remove_odds(my_numbers)

    # Print both lists
    print("Original list:", my_numbers)
    print("List without odd numbers:", even_numbers)


if __name__ == "__main__":
    main()
