# Try to read and convert the user's input to an integer.
try:
    x = int(input("Enter a number: "))
    print(f"You entered: {x}")
# Handle invalid integer input.
except ValueError:
    print("That's not a valid number. Please enter an integer.")

# Try to read and convert the user's input to an integer.
try:
    x = int(input("Enter a number: "))
    
# Handle invalid integer input.
except ValueError:
    print("That's not a valid number. Please enter an integer.")

# Print the value stored by the try block, if available.
print(f"You entered: {x}")


# Try to read an integer and run success code only when conversion works.
try:
    x = int(input("Enter a number: "))
    
# Handle invalid integer input.
except ValueError:
    print("That's not a valid number. Please enter an integer.")
# Print the entered value only when no exception occurs.
else:
    print(f"You entered: {x}")
# Keep prompting until a valid integer is entered.
while True:
    try:
        x = int(input("Enter a number: "))
        
# Handle invalid integer input.
    except ValueError:
        print("That's not a valid number. Please enter an integer.")
# Exit the loop after successful integer conversion.
    else:
        break
# Print the valid integer entered by the user.
print(f"You entered: {x}")


# Define the program's main function.
def main():
    # Get a valid integer from the helper function.
    x = get_int()
    # Print the valid integer.
    print(f"You entered: {x}")
# Define a helper that repeatedly prompts until input is valid.
def get_int():
    while True:
        try:
            x = int(input("Enter a number: "))
# Handle invalid integer input.
        except ValueError:
            print("That's not a valid number. Please enter an integer.")
# Exit the loop after successful integer conversion.
        else:
            break
    # Return the valid integer.
    return x

# Run the main function.
main()