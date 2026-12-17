# Armstrong Number Check
num = int(input("Enter a number: "))
temp = num
sum = 0
while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp //= 10
if sum == num:
    print(num, "The number is an Armstrong number.")
else:
    print(num, "The number is not an Armstrong number.")

# Print right-angled triangle Number Pattern using a Loop
n = int(input("Enter the number of rows: "))
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

#  Print the decreasing pattern
n = int(input("Enter the number of rows: "))
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

# Print the alternate numbers pattern
n = int(input("Enter the number of rows: "))
num = 1
for i in range(1, n + 1):
    for j in range(i):
            print(num, end=" ")
            num += 2
    print()

# Print Alphabet pyramid (A, BB, CCC) pattern
n = int(input("Enter the number of rows: "))
for i in range(n):
    char = chr(65 + i)
    for j in range(i+1):
        print(char, end="")
    print()

# 24. Hollow square pattern
n = int(input("Enter the size of the square: "))
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# 25. Print pyramid pattern of stars
n = int(input("Enter the number of rows: "))
for i in range(1, n + 1):
    print(" " * (n - i) , end="")
    print("* " * i)

# 26. Print full multiplication table (1 to 10)
for i in range(1, 11):
    print(f"Multiplication table for {i}:")
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")

# 27. List Cumulative Sum: Each element is the sum of all previous elements in the list.
numbers = [1, 2, 3, 4, 5]
cumulative_sum = []
total = 0
for num in numbers:
    total += num
    cumulative_sum.append(total)
print("Original list:", numbers)
print("Cumulative sum:", cumulative_sum)


# 28. Dictionary Filter: Extract pairs where value exceeds a threshold.
my_dict = {"a": 5, "b": 10, "c": 15, "d": 20}
threshold = int(input("Enter the threshold value: "))


# 29. Find common elements (Intersection) using loop

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common_elements = []
for item in list1:
    if item in list2:
        common_elements.append(item)
print("Common elements:", common_elements)

# 30. Remove duplicates without set
numbers = [1, 2, 3, 2, 4, 5, 1, 6]
unique = []
for num in numbers:
    if num not in unique:
        unique.append(num)
print("Original list:", numbers)
print("List after removing duplicates:", unique)

