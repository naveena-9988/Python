# Program to store and print names of five cities

cities = []

# Read 5 city names from the user
for i in range(5):
    city = input(f"Enter the name of city {i+1}: ")
    cities.append(city)

print("\nThe cities you entered are:")

# Print each city name, one per line
for city in cities:
    print(city)
