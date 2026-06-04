###########  Python Functions (Part2)
####### 1- Number of Arguments
#his function expects 2 arguments,
# and gets 2 arguments:
def my_function(fname, lname):
  print(fname + " " + lname)
my_function("Emil", "Refsnes")

#This function expects 2 arguments,
# but gets only 1:
def my_function(fname, lname):
  print(fname + " " + lname)

my_function("Emil","Emil")


########  2- Arbitrary Arguments, *args
#If the number of arguments is unknown
#add a * before the parameter name:
def my_function(*kids):
  print(kids)
  print("The youngest child is " + kids[2])

my_function("Emil", "Nelson","CR7")
#############
def my_function(*kids):
  print("Kids number are :",  len(kids))
my_function()
my_function("Emil")
my_function("Tobias", "Emil")
my_function("Emil", "Tobias", "Linus")
my_function("Emil", "Tobias", "Linus","Amine")



###########  Python Functions (Part3)
####### 1- Keyword Arguments
#Note : This way the order of the
# arguments does not matter.

def my_function(child3, child2, child1):
  print("The youngest child is " + child1)
my_function(child1 = "Emil", child2 = "Tobias", child3 = "CR7")

####### 2- Arbitrary Keyword Arguments, **kwargs
#If the number of keyword arguments
#is unknown, add a double ** before
#the parameter name:
def my_function(**kid):
  print("His last name is " + kid["lname"])
my_function(fname = "Tobias", lname = "Refsnes")


###########  Python Functions (Part4)
######## 1- Default Parameter Value

def my_function(country = "Norway"):
  print("I am from " + country)

my_function("Sweden")
my_function("India")
my_function()
my_function("Brazil")


######### 2-Passing a List as an Argument
def my_function(food):
  for x in food:
    print(x)

fruits = ["apple", "banana", "cherry"]
my_function(fruits)


###########  Python Functions (Part5)
###### 1-Positional-Only Arguments
def my_function(x, /):
  print(x)

my_function(3)

######
def my_function(x):
  print(x)

my_function(x = 3)

########
#But when adding the , / you will
# get  an error if you try
# to send a keyword argument:
def my_function(x, /):
  print(x)

my_function(x = 3)


######### 2- Keyword-Only Arguments
def my_function(*, x):
  print(x)

my_function(x = 3)
########
def my_function(x):
  print(x)

my_function(3)
########
#But with the *, you will get
#an error if you try to send
#a positional argument:

def my_function(*, x):
  print(x)

my_function(3)
######### 3-Combine Positional-Only and Keyword-Only

#Note:
#Any argument before the / , are positional-only,
# and any argument after the *, are keyword-only.

def my_function(a, b, /, *, c, d):
  print(a + b + c + d)
my_function(5, 6, c = 7, d = 8)

