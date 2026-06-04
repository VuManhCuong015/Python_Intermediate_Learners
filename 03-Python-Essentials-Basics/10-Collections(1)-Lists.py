
################  Python Lists

######## 1-List

list1 = ["apple", "banana", "cherry"]
print(list1)

######## 2-List Items

list1 = ["apple", "banana", "cherry", "apple", "cherry"]
print(list1)

######## 3-List Length

list1 = ["apple", "banana", "cherry"]
print(len(list1))


######## 4-List Items - Data Types

list1 = ["apple", "banana", "cherry"]
list2 = [1, 5, 7, 9, 3]
list3 = [True, False, False]

print(list1)
print(list2)
print(list3)

########

list1 = ["abc", 34, True, 40, "male"]
print(list1)

########  type()

mylist = ["apple", "banana", "cherry"]
print(type(mylist))


########The list() Constructor

# note the double round-brackets
mylist = list(("apple", "banana", "cherry"))
print(mylist)













################  Python - Access List Items
######## 1-Access Items

mylist = ["apple", "banana", "cherry"]
print(mylist[0])
print(mylist[1])
print(mylist[2])

######## 2-Negative Indexing
mylist2 = ["apple", "banana", "cherry"]
print(mylist2[-1])
print(mylist[-2])
print(mylist[-3])

######## 3-Range of Indexes
#mylist3[start_value:end_value]
# always the end_value is excluded

mylist3 = ["apple", "banana", "cherry",
           "orange", "kiwi", "melon", "mango"]

print(mylist3[2:5])

#delete the start value

mylist3 = ["apple", "banana", "cherry",
           "orange","kiwi", "melon", "mango"]

print(mylist3[:5])
#Delete the end value

mylist3 = ["apple", "banana", "cherry", "orange",
           "kiwi", "melon", "mango"]
print(mylist3[2:])




print(mylist3[:])



######## 4-Range of Negative Indexes


mylist4 = ["apple", "banana", "cherry", "orange",
           "kiwi", "melon", "mango"]
print(mylist4[-len(mylist4):-1])

####### 5-Check if Item Exists

mylist4 = ["apple", "banana", "cherry"]
if "apple" in mylist4:
  print("Yes, 'apple' is in the fruits list")





################  Python - Change List Items
######## 1-Change Item Value

mylist = ["apple", "banana", "cherry"]
mylist[1] = "blackcurrant"
print(mylist)


######## 2-Change a Range of Item Values
mylist = ["apple", "banana", "cherry",
          "orange", "kiwi"]
print("N°of items before change : ",len(mylist))
mylist[1:3] = ["blackcurrant", "watermelon"]
print(mylist)
print("After change : " , len(mylist))

#-----------------------------------------------------
# The length of the list will change when the
# number of items inserted does not match the
# number of items replaced.
#-----------------------------------------------------
# Case 1: Insert more items than you replace
# Case 2: Insert less items than you replace

# Case 1: Insert more items than you replace

mylist = ["apple", "banana", "cherry"]
print("N°items before change:",len(mylist))
mylist[1:2] = ["blackcurrant", "watermelon"]
print(mylist)
print("after change: ",len(mylist))

# Case 2: Insert less items than you replace

mylist = ["apple", "banana", "cherry"]
print("Number of items before change : ",len(mylist))
mylist[1:3] = ["watermelon"]
print(mylist)
print("Number of items after change : ",len(mylist))




################  Python - Add List Items
######## 1-Append Items

thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(thislist)

######## 2-Insert Items

mylist = ["apple", "banana", "cherry"]
mylist.insert(1, "orange")
print(mylist)


######## 3-Extend List

mylist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
mylist.extend(tropical)
print(mylist)



######## 4-Add Any Iterable

mylist = ["apple", "banana", "cherry"]
mytuple = ("kiwi", "orange")
mylist.extend(mytuple)
print(mylist)



################ Python - Remove List Items
######## 1-Remove Specified Item

thislist = ["apple", "banana", "cherry"]
thislist.remove("banana")
print(thislist)

###
thislist = ["apple", "banana", "cherry", "banana", "kiwi"]
thislist.remove("banana")
print(thislist)


######## 2- Remove Specified Index

# method pop()
thislist = ["apple", "banana", "cherry"]
thislist.pop(1)
print(thislist)

###
thislist = ["apple", "banana", "cherry"]
thislist.pop()
print(thislist)



### del keyword
thislist = ["apple", "banana", "cherry"]
del thislist[0]
print(thislist)

###
thislist = ["apple", "banana", "cherry"]
del thislist
#print(thislist)

######## 3-Clear the List
thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(thislist)


################ Python - Loop Lists

######## 1-Loop Through a List

thislist = ["apple", "banana", "cherry"]
for x in thislist:
  print(x)


######## 2-Loop Through the Index Numbers

thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])

######## 3-Using a While Loop

thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1

######## 4-Looping Using List Comprehension

thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]




################ Python - List Comprehension
######## 1-List Comprehension
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []
for x in fruits:
  if "a" in x:
    newlist.append(x)
print(newlist)

####
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x]
print(newlist)

######## 2-The Syntax
#newlist = [expression for item in iterable if condition == True]
######## A-Condition
newlist = [x for x in fruits if x != "apple"]
print(newlist)

########
newlist = [x for x in fruits]
print(newlist)

####### B-Iterable

newlist = [x for x in range(10)]
print(newlist)

#######
newlist = [x for x in range(10) if x < 5]
print(newlist)

####### C-Expression
#Set the values in the new list to upper case:
newlist = [x.upper() for x in fruits]
print(newlist)

###
#Set all values in the new list to 'hello':
newlist = ['hello' for x in fruits]
print(newlist)

###
#Return "orange" instead of "banana":
newlist = [x if x != "banana" else "orange" for x in fruits]
print(newlist)



################ Python - Sort Lists
######## 1-Sort List Alphanumerically

thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
print(thislist)

###
thislist = [100, 50, 65, 82, 23]
thislist.sort()
print(thislist)

######## 2-Sort Descending
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse = True)
print(thislist)

###
thislist = [100, 50, 65, 82, 23]
thislist.sort(reverse = True)
print(thislist)

######## 3-Customize Sort Function
def myfunc(n):
  return abs(n - 50)

thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
print(thislist)


######## 4-Case Insensitive Sort
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort()
print(thislist)

###
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key = str.lower)
print(thislist)


######## 5-Reverse Order
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.reverse()
print(thislist)




################ Python - Copy
list1 = ["apple", "banana", "cherry"]
list2 = list1
print("list 1 initialy: ", list1)
print("list 2 initialy: ", list2)

list2[1] = "Orange"

print("list 2 : ", list2)
print("list 1 : ", list1)

######## 1-Copy a List

thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print("copy",mylist)

mylist[1] = "Orange"
print("mylist",mylist)
print("Initial list", thislist)

######## 2-Use the list() method(Constructor)
thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print("copy",mylist)

mylist[1] = "Orange"
print("after change",mylist)
print("Initial List",thislist)


######## 3-Use the slice Operator
thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print("copy",mylist)

mylist[1] = "Orange"
print("after change",mylist)
print("Initial List",thislist)