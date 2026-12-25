# try:
#     x = int(input("Enter a number: "))
#     print(f"You entered: {x}")
# except ValueError:
#     print("That's not a valid number. Please enter an integer.")

# try:
#     x = int(input("Enter a number: "))
    
# except ValueError:
#     print("That's not a valid number. Please enter an integer.")

# print(f"You entered: {x}")


# try:
#     x = int(input("Enter a number: "))
    
# except ValueError:
#     print("That's not a valid number. Please enter an integer.")
# else:
#     print(f"You entered: {x}")
# while True:
#     try:
#         x = int(input("Enter a number: "))
        
#     except ValueError:
#         print("That's not a valid number. Please enter an integer.")
#     else:
#         break
# print(f"You entered: {x}")


def main():
    x = get_int()
    print(f"You entered: {x}")
def get_int():
    while True:
        try:
            x = int(input("Enter a number: "))
        except ValueError:
            print("That's not a valid number. Please enter an integer.")
        else:
            break
    return x

main()