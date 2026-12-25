# Read the first number and convert it to an integer.
x = int(input("Enter a number? "))
# Read the second number and convert it to an integer.
y = int(input("Enter another number? "))

# Compare the first number with the second number.
if x > y:
    # Print when x is greater than y.
    print(f"{x} is greater than {y}")
elif x < y:
    # Print when x is less than y.
    print(f"{x} is less than {y}")
else:
    # Print when both numbers are equal.
    print(f"{x} is equal to {y}")


# Read the score and convert it to an integer.
score = int(input("Enter your score: "))
# Assign a letter grade for a score from 90 through 100.
if score >= 90 and score <= 100:
    print("You got an A")
# Assign a letter grade for a score from 80 through 89.
elif score >= 80 and score < 90:
    print("You got a B")
# Assign a letter grade for a score from 70 through 79.
elif score >= 70 and score < 80:
    print("You got a C")
# Assign a letter grade for a score from 60 through 69.
elif score >= 60 and score < 70:
    print("You got a D")
else:
    # Assign an F grade to scores below 60.
    print("You got an F")

# Define the main function for the even-or-odd example.
def main():
    # Read a number and convert it to an integer.
    x = int(input("Enter a number? "))
    # Check whether the number is even.
    if is_even(x):
        print(f"{x} is even")
    else:
        print(f"{x} is odd")

# Return True when n is evenly divisible by 2.
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
# Run the even-or-odd example.
main()
# Check whether 9 is even; the result is not printed.
is_even(9)

# Read a name from the user.
name = input("Enter your name: ")
# Compare the name against several pattern cases.
match name:
    # Match both Alice and Boby.
    case "Alice" | "Boby":
        print("Hello Alice!")
    # Match the name Bob.
    case "Bob":
        print("Hello Bob!")
    # Match any name not handled by the previous cases.
    case _:
        print(f"Hello {name}!")