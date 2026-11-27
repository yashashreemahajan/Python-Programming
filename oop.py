# 1. Student Management System
# Create a Student class with:
# - Instance variables: name, roll_no, marks.
# - Create a constructor to initialize student details.
# - Create a method display_details() to display student information.
# - Create three student objects and display their details.

class student:
    def __init__(self, name, rollno, marks):
        self.name = name
        self.rollno = rollno
        self.marks = marks

    def display_details(self):
        print(self.name)
        print(self.rollno)
        print(self.marks)

s1 = student("Diya", 30, 60)
s2 = student("Yashashree", 32, 75)
s3 = student("Tina", 33, 80)

s1.display_details()
s2.display_details()
s3.display_details()

# ----------------------------------------------------------

# 2. Bank Account – Encapsulation
# Create a BankAccount class with:
# - Private variable __balance.
# - Constructor to initialize account holder name and balance.
# - Create deposit() method to add money.
# - Create withdraw() method to withdraw money.
# - Create display_balance() method.
# - Do not allow withdrawal if the amount exceeds the available balance.

class bankAccount:
    def __init__(self,holder_name, balance):
        self.holder_name=holder_name
        self.__balance= balance

    def deposit(self, amount):
        self.__balance += amount
        print("Deposit successful")

    def withdraw(self,amount):
        if amount < self.__balance:
            self.__balance -= amount
            print("Withdrawal successful")
        else:
            print("Invalid amount")

    def display_balance(self):
        print("Account holder name: ",self.holder_name)
        print("Current balance: ",self.__balance)
      

b = bankAccount("Shruti", 20000)
b.display_balance()
print(b.deposit(5000))
print(b.withdraw(1000))
b.display_balance()

# -----------------------------------------------------

# 3. Employee Salary – Inheritance
# Create a parent class Employee with:
# - Variables: name, employee_id, salary.
# - Method display_employee().
# Create a child class Manager with:
# - Additional variable department.
# - Method display_manager().
# Use inheritance to access the parent class properties and methods.

class Employee:
    
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.__salary = salary


    def display_employee(self):
        print("Employee Name: ", self.name)
        print("Employee ID: ", self.employee_id)
        print("Salary: ", self.__salary)

class Manager(Employee):
    def __init__(self, name, employee_id, salary, department):
        super().__init__(name, employee_id, salary)
        self.department = department

    def display_manager(self):
        self.display_employee()
        print("Department: ", self.department)

m=Manager("Raj", 111, 30000, "IT")
m.display_manager()

# ----------------------------------------------------------

# 4. Payment System – Polymorphism
# Create three classes:
# - CreditCard
# - UPI
# - NetBanking
# Each class should have a method called payment().
# Implement the method differently in each class to display the respective payment method.
# Call the same method using different objects.

class CreditCard:

    def payment(self):
        print("Payment made using Credit Card")

class UPI:

    def payment(self):
        print("Payment made using UPI")

class NetBanking:

    def payment(self):
        print("Payment made using Net Banking")


c=CreditCard()
c.payment()

u=UPI()
u.payment()

n=NetBanking()
n.payment()

# --------------------------------------------------------------

# 5. Vehicle Management – Method Overriding
# Create a parent class Vehicle with a method start().
# Create three child classes:
# - Car
# - Bike
# - Bus
# Override the start() method in each child class with different messages.
# Create objects and call the methods.

class vehicle:
    def start(self):
        print("Vehicle started")

class car(vehicle):
    def start(self):
        print("Car started")

class bike(vehicle):
    def start(self):
        print("Bike started")

class bus(vehicle):
    def start(self):
        print("Bus started")

c=car()
c.start()

b=bike()
b.start()

s=bus()
s.start()


# ---------------------------------------------------------------

# 6. Shape Calculator – Abstraction
# Create an abstract class Shape using the ABC module.

# Requirements:
# - Create an abstract method calculate_area().
# - Create a child class Rectangle.
# - Create a child class Circle.
# - Implement calculate_area() differently in both child classes.
# - Create objects and calculate their areas.

from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def calculate_area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        print("Area of Rectangle: ", self.length * self.width)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        print("Area of Circle: ", 3.14 * self.radius * self.radius)

r=Rectangle(5, 10)
r.calculate_area()

c=Circle(5)
c.calculate_area()


# ---------------------------------------------------------------------------------

# 7. Library Management – Constructor and Methods
# Create a Book class with:
# - Instance variables: book_name, author, price.
# - Constructor to initialize book details.
# - Method display_book().
# - Method apply_discount(discount) to reduce the book price.
# Create three book objects and demonstrate all methods.

class book:
    def __init__(self, book_name, author, price):
        self.book_name = book_name
        self.author = author
        self.price = price

    def display_book(self):
        print("Book Name: ", self.book_name)
        print("Author: ", self.author)
        print("Price: ", self.price)

    def apply_discount(self, discount):
        self.price -= discount
        print("Discount applied")
        print("New Price: ", self.price)

b1=book("Python Programming", "John", 300)
b2=book("Java Programming", "James", 400)
b3=book("C++ Programming", "David", 500)

b1.display_book()
b1.apply_discount(50)
b2.display_book()
b2.apply_discount(80)
b3.display_book()
b3.apply_discount(100)


# ------------------------------------------------------------

# 8. Hospital Management – Multilevel Inheritance
# Create three classes:
# - Person: Store name and age.
# - Doctor: Inherit from Person and add specialization.
# - Surgeon: Inherit from Doctor and add operation experience.
# Display all information using methods.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name: ", self.name)
        print("Age: ", self.age)

class doctor(Person):
    def __init__(self, name, age, specialization):
        super().__init__(name, age)
        self.specialization = specialization

    def display_doctor(self):
        self.display_person()
        print("Specialization: ", self.specialization)

class surgeon(doctor):
    def __init__(self, name, age, specialization, operation_exp):
        super().__init__(name, age, specialization)
        self.operation_exp = operation_exp

    def display_surgeon(self):
        self.display_doctor()
        print("Operation Experience: ", self.operation_exp)

s=surgeon("Rahul", 35, "Cardiologist", 10)
s.display_surgeon()


# ------------------------------------------------------------------------------------

# 9. Employee Access – Encapsulation and Inheritance
# Create a parent class Employee with:
# - Private variable __salary.
# - Constructor to initialize employee details.
# - Method get_salary() to access salary.
# - Method set_salary() to update salary with validation.
# Create a child class Developer that inherits from Employee and adds a programming language variable.
# Display developer information and salary.


class employee:
    def __init__(self, name, emp_id, salary):
        self.name =name
        self.emp_id =emp_id    
        self.__salary =salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary=salary
            print("Salary updated successfully.")
        else:
            print("Invalid salary!")

    def display_employee(self):
        print("Employee Name: ", self.name)
        print("Employee ID: ", self.emp_id)
        print("Salary: ", self.__salary)


class developer(employee):
    def __init__(self, name, emp_id, salary, language):
        super().__init__(name, emp_id, salary)
        self.language = language

    def display_developer(self):
        self.display_employee()
        print("Programming Language: ", self.language)

d=developer("Raj", 101, 20000, "Python")
d.display_developer()
d.get_salary()
d.set_salary(30000)
print("Updated Salary:", d.get_salary())

# ----------------------------------------------------------------------------

# 10. Food Ordering System – All-in-One OOP
# Create an abstract class FoodOrder.

# Requirements:
# 1. Create an abstract method calculate_bill().
# 2. Create a child class PizzaOrder.
# 3. Create a child class BurgerOrder.
# 4. Use constructors to initialize food quantity and price.
# 5. Implement calculate_bill() differently in both child classes.
# 6. Use encapsulation for the order quantity.
# 7. Create objects for both food types.
# 8. Display the final bill.

from abc import ABC, abstractmethod

class FoodOrder(ABC):

    def __init__(self, quantity, price):
        self.__quantity = quantity
        self.price = price

    def get_quantity(self):
        return self.__quantity

    def set_quantity(self, quantity):
        if quantity > 0:
            self.__quantity = quantity
        else:
            print("quantity must greater than zero!")

    @abstractmethod
    def calculate_bill(self):
        pass

class PizzaOrder(FoodOrder):

    def __init__(self, quantity, price):
        super().__init__(quantity, price)

    def calculate_bill(self):
        total = self.price * self.get_quantity()
        print("Pizza Total Bill: Rs.", total)
    
class BurgerOrder(FoodOrder):

    def __init__(self, quantity, price):
        super().__init__(quantity, price)

    def calculate_bill(self):
        total = self.price * self.get_quantity()
        print("Burger Total Bill: Rs.", total)


p = PizzaOrder(4, 300)
b = BurgerOrder(2, 200)

p.calculate_bill()
b.calculate_bill()
