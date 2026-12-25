# Examples of while and for loops.

# Count down from 3, printing a greeting each time.
i = 3
while i != 0:
    print("Hello, World!")
    i = i - 1

# Count up from 0 through 3, printing a greeting each time.
i = 0
while i <= 3:
    print("Hello, World!")
    i += 1

# Iterate over each item in a list.
for i in [1, 2, 3]:
    print("Hello, World!")

# Repeat an action three times without using the loop variable.
for _ in range(3):
    print("meow")

# Repeat text using string multiplication and newline characters.
print("meow\n" * 3)

# Repeat text on one line without printing a final newline.
print("meow " * 3, end="")

# Keep asking for a value until the condition breaks the loop.
while True:
    n = input("What's n? ")
    if n > 0:
        continue
    else:
        break

# Ask for a value, then break when it is positive.
while True:
    n = input("What's n? ")
    if n > 0:
        break
    for i in range(n):
        print("meow")

# Define the main function for prompting and printing meows.
def main():
    meow(get_number())
# Repeatedly prompt until a positive number is entered.
def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n
# Print "meow" n times.
def meow(n):
    for _ in range(n):
        print("meow")
# Run the prompting and meow example.
main()

# Create a list of students and access entries by index.
students = ["Alice", "Bob", "Charlie"]
print(students[0])
print(students[1])
print(students[2])

# Use a loop index to print each student with a one-based number.
students = ["Alice", "Bob", "Charlie"]
for i in range(len(students)):
    print(i+1,students[i])

# Map student names to their houses and look up each house.
students = {"Alice": "Gryffindor", "Bob": "Hufflepuff", "Charlie": "Ravenclaw"}
print(students["Alice"])
print(students["Bob"])
print(students["Charlie"])

# Iterate over the dictionary's keys.
for student in students:
    print(student)

# Re-create the student-to-house mapping and look up each house.
students = {"Alice": "Gryffindor", "Bob": "Hufflepuff", "Charlie": "Ravenclaw"}
print(students["Alice"])
print(students["Bob"])
print(students["Charlie"])

# Print each student and corresponding house on the same line.
for student in students:
    print(student, students[student], sep=", ")

# Re-create the student-to-house mapping and look up each house.
students = {"Alice": "Gryffindor", "Bob": "Hufflepuff", "Charlie": "Ravenclaw"}
print(students["Alice"])
print(students["Bob"])
print(students["Charlie"])

# Iterate over the dictionary's keys and print each key.
for student in students:
    print(student, sep=", ")

# Print one hash mark three times, on separate lines.
for i in range(3):
    print("#")
# Define a function that prints a vertical column of hash marks.
def print_column(n):
    for _ in range(n):
        print("#")

# Define and run an example that prints a column.
def main():
    print_column(3)

# Define a function that prints a column of the requested height.
def print_column(height):
    for _ in range(height):
        print("#")
# Run the column example.
main()

# Define an example that prints one row of hash marks.
def main():
    print_row(3)

# Print width hash marks on one line.
def print_row(width):
    for _ in range(width):
        print("# ", end="")
    print()
# Run the row example.
main()


# Define an example that prints three rows of question marks.
def main():
    print_row(4)

# Print three question marks per row.
def print_row(width):
    for _ in range(3):
        print("? "* 3)
    
# Run the question-mark example.
main()


# Define an example that prints a square of hash marks.
def main():
    print_square(3)
# Print hash marks for the requested square size.
def print_square(size):
    for _ in range(size):
        print("# " , end="")
        print()

# Run the first square example.
main()

# Define the final square-printing example.
def main():
    print_square(3)
# Print one row for each row in the square.
def print_square(size):
    for j in range(size):
        print_row(size)
# Print a row containing width hash marks.
def print_row(width):
    print("# " * width)
        
# Run the final square example.
main()
