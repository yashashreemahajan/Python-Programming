
# 1. 

print("Student Information:\n ")
stud_name=input("\nEnter your name: ")
stud_age=int(input("Enter your age: "))
stud_college_name=input("Enter your college name: ")
stud_course=input("Enter your course: ")

print("\nStudent name: ", stud_name, "\nStudent age: ", stud_age, "\nCollege name: ", stud_college_name, "\nCourse: ", stud_course)

# 2

print("\nEmployee Details:\n ")
emp_name=input("Enter Employee name: ")
emp_id=int(input("Enter employee Id: "))
emp_dept=input("Enter employee department: ")
emp_salary=float(input("Enter employee salary: "))

print("\nEmployee name: ", emp_name, "\nEmployee Id: ", emp_id, "\nEmployee department: ", emp_dept, "\nEmployee salary: ", emp_salary)

# 3

print("\nPersonal Introduction:\n ")
first_name=input("Enter your first name: ")
last_name=input("Enter your last name: ")
city=input("Enter your city: ")
profession=input("Enter your profession: ")

print("\nFirst name: ", first_name, "\nLast name: ", last_name, "\nCity: ", city, "\nProfession: ", profession)

# 4

first_num=int(input("Enter first number: "))
second_num=int(input("Enter second number: "))

print("\nFirst number: ", first_num, "\nSecond number: ", second_num)

# 5

first_num=int(input("\nEnter first number: "))
second_num=int(input("Enter second number: "))
addition=first_num+second_num

print("\nFirst number: ", first_num, "\nSecond number: ", second_num, "\nAddition: ", addition)

# 6

maths_marks=int(input("\nEnter Maths marks: "))
python_marks=int(input("Enter Python marks: "))
sql_marks=int(input("Enter SQL marks: "))

total_marks=maths_marks+sql_marks+python_marks
avg_marks=total_marks/3

print("\nTotal_marks: ", total_marks)
print("\nAverage_marks: ", avg_marks)

# 7

length=int(input("\nEnter length of rectangle: "))
breadth=int(input("Enter breadth of rectangle: "))
area=length*breadth
perimeter=2*(length+breadth)

print("\nArea: ", area)     
print("\nPerimeter: ", perimeter)

# 8

basic_salary=float(input("\nEnter basic salary: "))
hra=float(input("Enter HRA: "))
da=float(input("Enter DA: "))

total_salary=basic_salary+hra+da
print("\nTotal Salary: ", total_salary)

# 9

product_name=input("\nEnter product name: ")
product_price=float(input("Enter product price: "))
quantity=int(input("Enter quantity: "))

total_amount=product_price*quantity
print("\nTotal amount= ", total_amount)

# 10 For printing degree celsius press alt0176

temp_celsius=float(input("\nEnter temperature in Celsius: °c"))
temp_fahrenheit=(temp_celsius*9/5)+32

print("\nTemperature in Fahrenheit: ", temp_fahrenheit)