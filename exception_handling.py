# exception handling using try-except blocks 
n=10
try:
    print(n/0)
except ZeroDivisionError:
    print("can't divide by zero")

# try-except-else blocks
try:
    print("hello")
except:
    print("error occured")
else:
    print("no error occured")

# try-except-finally blocks
# try:
#     print("hello")
# except:
#     print("someting wrong")
# finally:
#     print("all good")

# use in program
# try:
#     num1=int(input("enter an integer:"))
#     num2=int(input("enter another integer:"))
#     result=num1/num2
# except (ValueError, ZeroDivisionError)as e:
#     print(e)
# else:
#     print("result is:",result)
# finally:
#     print("program executed successfully")

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b
try:
    result = divide(10,0)
    print("Result:", result)
except ZeroDivisionError as e:
    print(e)

