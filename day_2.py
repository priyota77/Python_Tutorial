#write a program first 50 natural numbers.
#for loop
for i in range(1, 51):
    print(i)

#while loops
i = 1
while i<51:
    print(i)
    i = i + 1

# # 2> print all even numbers between 0 to 30
for i in range(0, 31):
    if i % 2 == 0:
        print(i)

i = 1
while i<31:
    if i % 2 == 0:
        print(i)


# # 2> print all oddnumbers between 0 to 30
for i in range(0, 31):
    if i % 2 != 0:
        print(i)

#3>using continue and break 
for i in range(1, 6):
    if i ==2:
        continue
    print(i)

for i in range(1, 6):
    if i == 4:
        break
    print(i)

i=0
while i<5:
    i=i+1
    if i==2:
        continue
    print(i)

i=0
while i<5:
    i=i+1
    if i==3:
        break
    print(i)

# combination of user input,function,conditional statements,loops.
# take one user input

def user_fun(range_value):
   for i in range(range_value):
    if i % 2 == 0:
       print(i)

p=int(input("enter the range value:"))
user_fun(p)