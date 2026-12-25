# Ask for a name, but do not use the entered value.
input("Enter your name? ")
# Print a fixed greeting.
print("Hello, world")

# Ask for a name and store it.
name = input("Enter your name? ")
# Print a greeting using the stored name.
print("Hello,", name)

# Ask for a name and store it.
name = input("Enter your name? ")
# Print the greeting text without a newline.
print("Hello, world ", end="")
# Print the name on the same line as the greeting.
print(name)

# Ask for a name and store it.
name = input("Enter your name? ")
# Use an f-string to combine the greeting and name.
print(f"Hello, {name}")

# Remove surrounding spaces and apply title capitalization to the name.
name = input("Enter your name? ").strip().title()
# Print the formatted name.
print(f"Hello, {name}")

# Convert the first entered value to an integer.
x = int(input("Enter a number? "))
# Convert the second entered value to an integer.
y = int(input("Enter another number? "))
# Calculate and display the sum of the integers.
print(f"The sum of {x} and {y} is {x + y}")

# Convert the first entered value to a floating-point number.
x = float(input("Enter a number? "))
# Convert the second entered value to a floating-point number.
y = float(input("Enter another number? "))
# Calculate and display the sum of the floating-point numbers.
print(f"The sum of {x} and {y} is {x + y}")

# Store the first value as a string.
x = (input("Enter a number? "))
# Store the second value as a string.
y = (input("Enter another number? "))
# Attempt to combine the string values with the + operator.
print(f"The sum of {x} and {y} is {x + y}")

# Convert the first entered value to a float.
x = float(input("Enter a number? "))
# Convert the second entered value to a float.
y = float(input("Enter another number? "))
# Round the sum to the nearest integer.
z = round(x + y)
# Print the rounded result.
print(z)

# Convert the first entered value to a float.
x = float(input("Enter a number? "))
# Convert the second entered value to a float.
y = float(input("Enter another number? "))
# Round the sum to the nearest integer.
z = round(x + y)
# Format the result with comma separators.
print(f"{z:,}")

# Convert the first entered value to a float.
x = float(input("Enter a number? "))
# Convert the second entered value to a float.
y = float(input("Enter another number? "))
# Round the quotient to the nearest integer.
z = round((x/y))
# Display the result with three decimal places.
print(f"{z:.3f}")

# Define a hello function with "world" as the default name.
def hello(to="world"):
    # Print a greeting for the provided name.
    print(f"Hello, {to}")

# Get and format a name from the user.
name = input("Enter your name? ").strip().title()
# Call hello with the formatted name.
hello(name)
# Print the formatted name separately.
print(name)

# Define a main-style hello function with "world" as the default name.
def main(to="world"):
    # Print a greeting for the provided name.
    print(f"Hello, {to}")

# Get and format a name, but do not call main in this example.
name = input("Enter your name? ").strip().title()




# Define a hello function that can accept an empty default name.
def hello(to=""):
    # Print a greeting for the provided value.
    print(f"Hello, {to}")
    # Return the value passed to the function.
    return to
# Call hello with a numeric value.
hello(6)


# Define the main function for the square example.
def main():
    # Ask for a value but leave it as a string.
    x = input("Enter a number? ")
    # Print a label and pass the string to square.
    print("square of", x, "is", square(x))

# Define a function that returns n multiplied by itself.
def square(n):
    return n * n
# Run the main function.
main()