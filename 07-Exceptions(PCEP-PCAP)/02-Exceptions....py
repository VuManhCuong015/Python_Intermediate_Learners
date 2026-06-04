#Exceptions in Python?

#Example 1
# def divide(a, b):
#     try:
#         result = a / b
#     except ZeroDivisionError:
#         print("division by zero")
#     else:
#         print("result is ", result)
#     finally:
#         print("Executing finally clause")
#
# #input du lieu tu ban phim
# try:
#     a = int(input("input a:"))
#     b = int(input("input b:"))
#
#     divide(a, b)
# except ValueError:
#     print("input a and b are not integers")


#Example 2
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("division by zero")
    else:
        print("result is ", result)
    finally:
        print("Executing finally clause")

def get_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Error: You must enter an integer!")

a = get_input("Enter a number a : ")
b = get_input("Enter a number b : ")
divide(a,b)
