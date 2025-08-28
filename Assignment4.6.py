import math


# Function to calculate unit price of pizza (€/m²)
def unit_price(diameter_cm, price_eur):
    radius_cm = diameter_cm / 2
    area_cm2 = math.pi * (radius_cm ** 2)
    area_m2 = area_cm2 / 10000  # convert cm² → m²
    return price_eur / area_m2


# Main program
def main():
    print("Enter details for Pizza 1:")
    d1 = float(input("Diameter (cm): "))
    p1 = float(input("Price (€): "))

    print("\nEnter details for Pizza 2:")
    d2 = float(input("Diameter (cm): "))
    p2 = float(input("Price (€): "))

    # Calculate unit prices
    up1 = unit_price(d1, p1)
    up2 = unit_price(d2, p2)

    print(f"\nPizza 1 unit price: {up1:.2f} €/m²")
    print(f"Pizza 2 unit price: {up2:.2f} €/m²")

    # Compare
    if up1 < up2:
        print("Pizza 1 gives better value for money.")
    elif up2 < up1:
        print("Pizza 2 gives better value for money.")
    else:
        print("Both pizzas have the same value for money.")


if __name__ == "__main__":
    main()
