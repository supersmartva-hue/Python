# x = int(input("Enter a number? "))
# y = int(input("Enter another number? "))

# if x > y:
#     print(f"{x} is greater than {y}")
# elif x < y:
#     print(f"{x} is less than {y}")  
# else:
#     print(f"{x} is equal to {y}")


# score = int(input("Enter your score: "))
# if score >= 90 and score <= 100:
#     print("You got an A")
# elif score >= 80 and score < 90:
#     print("You got a B")
# elif score >= 70 and score < 80:
#     print("You got a C")
# elif score >= 60 and score < 70:
#     print("You got a D")
# else:
#     print("You got an F")

# def main():
#     x = int(input("Enter a number? "))
#     if is_even(x):
#         print(f"{x} is even")
#     else:
#         print(f"{x} is odd")

# def is_even(n):
#     if n % 2 == 0:
#         return True
#     else:
#         return False
# main()
# is_even(9)

name = input("Enter your name: ")
match name:
    case "Alice" | "Boby":
        print("Hello Alice!")
    case "Bob":
        print("Hello Bob!")
    case _:
        print(f"Hello {name}!")