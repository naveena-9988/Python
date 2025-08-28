import random

# Monte Carlo approximation of pi

# Ask user for number of random points
N = int(input("Enter the number of random points to generate: "))

inside_circle = 0

for _ in range(N):
    # Generate random (x,y) between -1 and 1
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)

    # Check if point lies inside unit circle
    if x ** 2 + y ** 2 <= 1:
        inside_circle += 1

# Approximation of pi
pi_approx = 4 * inside_circle / N

print(f"Approximation of pi using {N} points: {pi_approx}")
