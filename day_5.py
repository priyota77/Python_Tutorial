#lambda function
x=lambda x: x + 10
print(x(5))

#check even or odd using lambda function
x=lambda x: print("even") if x%2==0 else print("odd")
x(7)

#recursion function
# 1 write a function which count from 5 to 0 using recursion
def count_num(x):
    if x<0:
        print("finished") #base case
    else:
        print(x)
        count_num(x - 1)

count_num(5)

#without recursion
def count_num(x):
    for x in range(x,-1,-1):
        print(x)

count_num(5)

# using while loops
def count_num(x):
    while x>=0:
        print(x)
        x-=1
count_num(5)

#factorial of a number using recursion
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)

print(factorial(5))
