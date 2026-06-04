# ################    Python For Loops(Part 1)
#
#
# ######## 1-Python For Loops
#
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#   print(x)
#
# ######## 2-Looping Through a String
#
# for x in "banana":
#   print(x)
#
#
# ######## 3-The break Statement
#
#
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#   print(x)
#   if x == "banana":
#     break
#
#
#
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#   if x == "banana":
#     break
#   print(x)
#
#
#
# ######## 4-The continue Statement
#
#
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#   if x == "banana":
#     continue
#   print(x)
#
#
# ######## 5-The range() Function
#
#
# for x in range(6):
#   print(x)
#
# # range(6) is not the values of 0 to 6,
# # but the values 0 to 5.
#
# ##### Using the start parameter:
#
#
# for x in range(2, 6):
#   print(x)
#
#
# ##### Increment the sequence with 3 (default is 1):
#
# for x in range(2, 30, 3):
#   print(x)


################    Python For Loops(Part 2)


######## 1-Else in For Loop

for x in range(6):
  print(x)
else:
  print("Finally finished!")


#Note: The else block will NOT be executed
#if the loop is stopped by a break statement.


for x in range(6):
  if x == 3: break
  print(x)
else:
  print("Finally finished!")


######## 2-Nested Loops
#The "inner loop" will be executed one time
#for each iteration of the "outer loop"


adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
  for y in fruits:
    print(x, y)

##------------

x = [1, 2]
y = [4, 5]

for i in x:
  for j in y:
    print(i, j)


######## 3- The pass Statement

for x in [0, 1, 2]:
    pass
