# Cruise Ship Cabin Class Program

# Ask user to enter the cabin class
cabin_class = input("Enter the cabin class (LUX, A, B, C): ")

# Check with if/elif/else
if cabin_class == "LUX":
    print("Upper-deck cabin with a balcony.")
elif cabin_class == "A":
    print("Above the car deck, equipped with a window.")
elif cabin_class == "B":
    print("Windowless cabin above the car deck.")
elif cabin_class == "C":
    print("Windowless cabin below the car deck.")
else:
    print("Invalid cabin class.")
