# Python script to determine the nature of roots of a quadratic equation

import math

# Input coefficients
a = float(input("Enter coefficient a (non-zero): "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

# Check if 'a' is zero
if a == 0:
    print("This is not a quadratic equation.")
else:
    # Calculate the discriminant
    discriminant = b**2 - 4*a*c

    # Determine the nature of the roots
    if discriminant > 0:
        print("The equation has two real and distinct roots.")
    elif discriminant == 0:
        print("The equation has real and equal roots.")
    else:
        print("The equation has imaginary (complex) roots.")
