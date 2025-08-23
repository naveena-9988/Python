# Zander size limit program

# Ask the fisher for the length of the zander
length = float(input("Enter the length of the zander in centimeters: "))

# Define the size limit
size_limit = 42

# Check if the fish meets the size requirement
if length < size_limit:
    difference = size_limit - length
    print(f"The zander is too small and must be released back into the lake.")
    print(f"It was {difference:.1f} cm below the size limit.")
else:
    print("The zander meets the size limit. You can keep it!")
