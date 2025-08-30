import math

# Project: Square Root Calculator

print("Welcome to the Square Root Calculator!")

# Ask the user for input
number = float(input("Enter a number: "))

# Check if number is non-negative
if number < 0:
    print("Sorry, square root of negative numbers is not real.")
else:
    result = math.sqrt(number)
    print(f"The square root of {number} is {result}")
