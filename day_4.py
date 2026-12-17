# match case
number = int(input("enter the match: "))
match number:
    case 1:
        print("number is 1")
    case 2:
        print("number is 4")
    case 3:
        print("number is 5")
    case _ :
        print("no match found")       

# function   
# without argument and without retrun value
def my_function():
    print("hello")
my_function()

# with argument and without return value
def my_function(a):
    print("value is",a)
number = int(input("enter the number: "))
my_function (number)

# without argument with retrun value
def my_function():
    return("hello")
print(my_function())
message = my_function()
print(message)

# with argument with return value
def my_function(a):
    return a
number = int(input("enter the number: "))
print(my_function(number))

# types of arguments in function
# 1>positional argement
def fun(a,b,c):
    return a+b-c
print(fun(4,6,5))

# 2>default argument
def fun(a,c,b=5):
    return a+b-c
# print(fun(4,6))
print(fun(4,6,3))

#3> keyword argument
def fun(a,b,c):
    return a+b-c
print(fun(a=4,c=6,b=5))

# 4>arbitrary argument:...positional *args
def fun(*numbers):
    for number in numbers:
        print(number)
number_list =[]
for i in range(5):
    num = int(input("Enter a number: "))
    number_list.append(num)

while True:
    numbers = input("enter number: ")
    if numbers == "stop":
        break
    number_list.append(int(numbers))

fun(number_list)

# 4>arbitrary argument:...keyword **kwargs
def fun(**numbers):
    print("1st number=", numbers["a"], "2nd number=", numbers["b"])
fun(a=5,b=10)    


