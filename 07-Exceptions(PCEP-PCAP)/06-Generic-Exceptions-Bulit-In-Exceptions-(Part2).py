#part 2 
########### 2- Built-in Exceptions:
"""
It’s generally recommended to catch specific
exceptions whenever possible, as this makes
the code easier to read , maintain and  get
more information about the error and track down
issues more easily.
"""

#Example 1
try:
    result = 1 / 0  # Division by zero, raises ArithmeticError (ZeroDivisionError)
except ArithmeticError as e:
    print(f"An arithmetic error occurred: {e}")


#Example 2
try:
    result = 1 / 0  # Division by zero, raises ZeroDivisionError
except ZeroDivisionError as e:
    print(f"An zerodivision error occurred: {e}")