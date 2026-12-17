# # for loop in list
# my_list = [10, 20, 30, 40, 50]
# for i in my_list:
#     print(i)

# while loop
my_list = [10, 20, 30, 40, 50]
i = 0
while i < len(my_list):
    print(my_list[i])
    i+=1


# taking user input in list
n = int(input("Enter the number of elements in the list: "))
number_list = []
for i in range(n):
    num = int(input("Enter a number: "))
    number_list.append(num)
print("The list is:", number_list)

# taking user input in list using function
def my_fun(range_value):
    number_list = []
    for i in range(range_value):
        num = int(input("Enter a number: "))
        number_list.append(num)
    print("The list is:", number_list)
n=int(input("Enter the number of elements in the list: "))
my_fun(n)  

# dictionary
n = int(input("Enter the number of elements in the list: "))
my_dictionary = {}
for i in range(n):
    key = input("Enter a key: ")
    value = int(input("Enter a value: "))
    my_dictionary[key] = value
print( my_dictionary)


numbers_of_students= int(input("Enter the number of students: "))
students = {}
for i in range(numbers_of_students):
    name = input("Enter a name: ")
    s1 = float(input("Enter marks for s1: "))
    s2 = float(input("Enter marks for s2: "))
    s3 = float(input("Enter marks for s3: "))
    students[name] = (s1, s2, s3)
print("students:", students)

for name, marks in students.items():
    total_marks = sum(marks)
    average_marks = total_marks / len(marks)
    print(f"student: {name}, total marks: {total_marks}, average marks: {average_marks}")
    if average_marks <= 40:
        print(f"student: {name} has failed.")
    else:
        print(f"student: {name} has passed.")


numbers_of_books= int(input("Enter the number of books: "))
books = {}
for i in range(numbers_of_books):
    title = input("Enter the title of the book: ")
    author = input("Enter the author of the book: ")
    price = float(input("Enter the price of the book: "))
    available = input("Enter availability (yes/no): ")
    books[title] = (author, price, available)
print(books)

for title, details in books.items():
    print(f"{title}: {details}")
    if details[1] > 500:
        print(f"{title} is premium.")

