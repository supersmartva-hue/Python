#while loops
# i = 3
# while i != 0:
#     print("Hello, World!")
#     i = i - 1

i = 0
# while i <= 3:
#     print("Hello, World!")
#     i += 1

# for i in [1, 2, 3]:
#     print("Hello, World!")

# for _ in range(3):
#     print("meow")

# print("meow\n" * 3)

# print("meow " * 3, end="")

# while True:
#     n = input("What's n? ")
#     if n > 0:
#         continue
#     else:
#         break

# while True:
#     n = input("What's n? ")
#     if n > 0:
#         break
#     for i in range(n):
#         print("meow")

# def main():
#     meow(get_number())
# def get_number():
#     while True:
#         n = int(input("What's n? "))
#         if n > 0:
#             return n
# def meow(n):
#     for _ in range(n):
#         print("meow")
# main()

# students = ["Alice", "Bob", "Charlie"]
# print(students[0])
# print(students[1])
# print(students[2])


# students = ["Alice", "Bob", "Charlie"]
# for i in range(len(students)):
#     print(i+1,students[i])

# students = {"Alice": "Gryffindor", "Bob": "Hufflepuff", "Charlie": "Ravenclaw"}
# print(students["Alice"])
# print(students["Bob"])
# print(students["Charlie"])

# for student in students:
#     print(student)

# students = {"Alice": "Gryffindor", "Bob": "Hufflepuff", "Charlie": "Ravenclaw"}
# print(students["Alice"])
# print(students["Bob"])
# print(students["Charlie"])

# for student in students:
#     print(student, students[student], sep=", ")

# students = {"Alice": "Gryffindor", "Bob": "Hufflepuff", "Charlie": "Ravenclaw"}
# print(students["Alice"])
# print(students["Bob"])
# print(students["Charlie"])

# for student in students:
#     print(student, sep=", ")

# for i in range(3):
#     print("#")
# def print_column(n):
#     for _ in range(n):
#         print("#")

# def main():
#     print_column(3)

# def print_column(height):
#     for _ in range(height):
#         print("#")
# main()

# def main():
#     print_row(3)

# def print_row(width):
#     for _ in range(width):
#         print("# ", end="")
#     print()
# main()


# def main():
#     print_row(4)

# def print_row(width):
#     for _ in range(3):
#         print("? "* 3)
    
# main()


# def main():
#     print_square(3)
# def print_square(size):
#     for _ in range(size):
#         print("# " , end="")
#         print()

# main()

def main():
    print_square(3)
def print_square(size):
    for j in range(size):
        print_row(size)
def print_row(width):
    print("# " * width)
        

main()