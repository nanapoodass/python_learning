# Read the two whole numbers to use in the calculations.
numerator = int(input("Enter the numerator: "))
denominator = int(input("Enter the denominator: "))

# Calculate the quotient and remainder.
result = numerator / denominator
remainder = numerator % denominator

# Display both results.
print(f"The result of {numerator} divided by {denominator} is {result}.")
print(f"The remainder of {numerator} divided by {denominator} is {remainder}.")
