# Function to calculate the sum of numbers in a list
def sum_list(numbers):
    return sum(numbers)


# Main program
def main():
    # Example list of integers
    my_numbers = [3, 7, 10, -2, 5]

    # Call the function
    total = sum_list(my_numbers)

    # Print the result
    print("The list is:", my_numbers)
    print("The sum of the numbers is:", total)


if __name__ == "__main__":
    main()
