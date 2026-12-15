
# 1. List – Remove Duplicate Elements
# Write a Python program to remove duplicate elements from a list without using set().

numbers = [10, 20, 10, 30, 20, 40, 50]
list=[]
for i in numbers:
    if i not in list:
        list.append(i)

print("Original List:",numbers)
print("List after removing duplicates:", list)


# ----------------------------------------------------------------------

# 2. List – Find Second Largest Number
# Write a program to find the second-largest number from a list without using the sort() method.

numbers = [10, 50, 30, 80, 60, 80,90]
largest=numbers[0]
second=numbers[0]
for i in numbers:
    if i> largest:
        second=largest
        largest=i
    if i>second and i!=largest:
        second = i
print("Second largest number: ",second)

# -------------------------------------------------------------------------

# 3. Set – Common Elements
# Write a program to find common elements between two sets.

set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}

common=set1.intersection(set2)
print("Common elements: ",common)


# -------------------------------------------------------------

# 4. Set – Unique Elements
# Write a program to find elements that are present in the first set but not in the second set.

set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}

result=set()
for i in set1:
    if i not in set2:
        result.add(i)
print("Unique Element:",result)


# ----------------------------------------------------------------------------

# 5. Tuple – Find Maximum and Minimum
# Write a program to find the maximum and minimum values from a tuple without using max() and min().

numbers = (45, 12, 78, 23, 90, 5)
max=numbers[0]
min=numbers[0]

for i in numbers:
    if i>max:
        max=i
    if i<min:
        min=i

print("Maximum Number:",max)
print("Minimum Number:",min)


# ----------------------------------------------------------------------

# 6. Dictionary – Student Marks
# Create a dictionary containing student names and their marks.

# Write a program to:
# - Display all student names and marks.
# - Find the student who scored the highest marks.
# - Calculate the average marks.
# - Display students who scored more than 60.

students = {"Rahul": 75,"Amit": 45,"Sneha": 90,"Priya": 65,"Rohit": 55}

print("Student details:")
for name,marks in students.items():
    print(name,":",marks)

highest=0
topper=0
for name, marks in students.items():
    if marks> highest:
        highest=marks
        topper=name

print("Topper:", topper)
print("Highest marks:",highest)

total=0
for marks in students.values():
    total+=marks
avg=total/len(students)
print("Average marks:",avg)

print("Student scored more than 60:")
for name,marks in students.items():
    if marks>60:
        print(name,":",marks)


# --------------------------------------------------------------------------------------------

# 7. Dictionary – Character Frequency
# Write a Python program to count the frequency of each character in a given string and store the result in a dictionary.

text = "programming"

frequency={}
for i in text:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] =1
print(frequency)


# ----------------------------------------------------------------------

# 8. Class & Object – Employee Management
# Create an Employee class with the following attributes:
# - Employee ID
# - Employee Name
# - Department
# - Salary
# Create a method display_details() to display employee information.

class employee:
    def __init__(self,id,name,dept,salary):
        self.id=id
        self.name=name
        self.dept=dept
        self.salary=salary

    def display_details(self):
        print("Employee ID: ",self.id)
        print("Employee Name: ",self.name)
        print("Employee Department: ",self.dept)
        print("Employee Salary: ",self.salary)

e1=employee(1,"Shreyash", "HR", 40000)
e2=employee(2,"Megha", "IT", 60000)
e3=employee(3,"Diya", "AI", 70000)

e1.display_details()
e2.display_details()
e3.display_details()


# ---------------------------------------------------------------------------

# 9. OOP – Bank Account
# Create a BankAccount class with the following attributes:
# - Account Number
# - Account Holder Name
# - Balance
# Create the following methods:
# 1. deposit() – Add money to the account.
# 2. withdraw() – Withdraw money from the account.
# 3. check_balance() – Display current balance.
# Condition:
# - Withdrawal should not be allowed if the balance is insufficient.
# - Deposit amount must be positive.

class BankAccount:
    def __init__(self,acc_no,name,balance):
        self.acc_no=acc_no
        self.name=name
        self.balance=balance

    def deposit(self, amount):
        if amount>0:
            self.balance += amount
            print("Amount deposited successfully")
        else:
            print("Deposited amount must be positive")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive")
        elif amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawal successfully")
        else:
            print("Insufficient balance")

    def check_balance(self):
        print("Account holder name:",self.name)
        print("Current Balance:",self.balance)

acc1=BankAccount(101,"Yashashree", 8000)
acc2=BankAccount(102,"Chaitrali", 6000)

acc1.deposit(3000)
acc1.withdraw(1000)
acc1.check_balance()

print("-----------------")

acc2.deposit(2000)
acc2.withdraw(1000)
acc2.check_balance()


# ----------------------------------------------------------------------------

# 10. OOP – Library Management System
# Create a class called Library with the following attributes:
# - Book ID
# - Book Name
# - Author Name
# - Availability Status
# Create the following methods:
# 1. add_book() – Add a new book.
# 2. display_books() – Display all books.
# 3. issue_book() – Issue a book.
# 4. return_book() – Return an issued book.
# Condition:
# - A book cannot be issued if it is already issued.
# - A book cannot be returned if it is already available.
# - Use multiple objects to manage books.

class library:
    def __init__(self,book_id,book_name,author):
        self.book_id=book_id
        self.book_name=book_name
        self.author=author
        self.status="Available"

    def add_books(self):
        print("Book added successfully:",self.book_name)

    def display_books(self):
        print("Book ID: ",self.book_id)
        print("Book Name: ",self.book_name)
        print("Author: ",self.author)
        print("Status: ",self.status)

    def issue_books(self):
        if self.status=="Available":
            self.status="Issued"
            print(self.book_name,"book issued successfully")
        else:
            print(self.book_name,"book is already issued")

    def return_book(self):
        if self.status == "Issued":
            self.status = "Available"
            print(self.book_name,"returned successfully")
        else:
            print(self.book_name,"is already available")

b1 = library(1,"Python Programming","James")
b2 = library(2, "Java Programming", "James Gosling")
b3 = library(3, "C Programming", "Dennis Ritchie")

b1.add_books()
b1.display_books()

b1.issue_books()
b1.issue_books()

b1.return_book()
b1.return_book()

b1.display_books()