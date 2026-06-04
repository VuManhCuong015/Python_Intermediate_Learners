#########               Generic Exceptions Vs Built-in Exceptions (Part 1)
######## 1- Generic Exceptions:
"""
However, using a catch-all exception handler
can also make it harder to debug code, as we
may not know exactly which type of exception
occurred and why."""

#Example 1
try:
    result = 1 / 0
except :
    print("An Exception  occurred")


#Example 2
try:
    result = 10 ** 1000
except:
    print("An Exception  occurred")




