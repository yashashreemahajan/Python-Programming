print("Start")
try:
    a = 10
    b = "Hello"
    print(a + b)
except TypeError:
    print("Cannot add integer and string")
print("End")

# ------------------------------------------------------

print("Start")
try:
    print(name)
except NameError:
    print("Variable is not defined")
print("End")

# ------------------------------------------------------

try:
    student={"name":"Yashashree", "age":20}
    print(student["marks"])
except KeyError:
    print("Key does not exist")

# ------------------------------------------------------

try:
    file=open("abc.txt", "r")
    print(file.read())
except FileNotFoundError:
    print("File not found")

# ------------------------------------------------------

try:
    a = int(input("Enter number: "))
    print(10 / a)
except (ValueError, ZeroDivisionError):
    print("Invalid input or division by zero")

# ------------------------------------------------------

try:
    a = 10
    b = 5
    result = a / b
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Result:", result)

# ------------------------------------------------------

try:
    num = 10 / 2
    print(num)
except ZeroDivisionError:
    print("Division error")
finally:
    print("Program completed")

# ------------------------------------------------------

try:
    numbers = [10, 20, 30]
    print(numbers[5])
except IndexError:
    print("List index is out of range")


