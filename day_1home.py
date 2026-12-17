1 #Write a Python program to accept two numbers from the user and display their difference

a=int(input("enter the first number:"))#type_casting
b=int(input("enter the second number:"))
difference =a-b
print("difference of two numbers: ",difference)

# 2 #Write a Python program to accept the radius of a circle and calculate its area.

radius = float(input("enter the radius of the circle: "))
area = 3.14 * radius * radius
print("area of the circle: ",area)

# 3 #Write a Python program to accept an integer and determine whether it is even or odd.

number = int(input("enter an integer: "))
if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")


#  #Write a Python program to accept two numbers and display the larger number.

a = int(input("enter the first number: "))
b = int(input("enter the second number: "))
if a > b:
    print("the larger number is: ", a)
else:
    print("the larger number is: ", b)

# #Write a Python program to accept a number and determine whether it is positive, negative, or zero.

number = int(input("enter a number: "))
if number > 0:
    print(number, "is positive")
elif number < 0:
    print(number, "is negative")
else:
    print(number, "is zero")

# #Write a Python program to accept the principal amount, rate of interest, and time, and calculate the simple interest.

p = float(input("enter the principal amount: "))
r = float(input("enter the rate of interest: "))
t = float(input("enter the time:  "))
simple_interest = (p * r * t) / 100
print("simple interest: ", simple_interest)

#  #Write a Python program to accept a temperature in Celsius and convert it into Fahrenheit.

celsius = float(input("enter the temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("temperature in Fahrenheit: ", fahrenheit)

# #Write a Python program to accept a person's age and determine whether the person is eligible to vote.

age = int(input("Enter the person's age: "))
if age >= 18:
    print("The person is eligible to vote")
else:
    print("The person is not eligible to vote")


#  #write a Python program to accept three numbers and calculate their total and average.
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))
total = a + b + c
average = total / 3
print("Total: ", total)
print("Average: ", average)

# #Write a Python program to accept a positive integer and calculate its factorial.
n = int(input("Enter a positive integer: "))
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print("Factorial of", n, "is", factorial)

