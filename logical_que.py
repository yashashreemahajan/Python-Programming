# 1. Prime Number: Write a program to check whether a given number is prime or not.

num=6
if num==1:
    print("1 is neither prime nor composite number")
elif num>1:
    for i in range(2,num):
        if num%i==0:
            print(num,"is not a prime number")
            break
    else:
        print(num,"is a prime number")



# 2. Largest of Three Numbers: Accept three numbers and find the largest without using max().

num1=5
num2=10
num3=20
if num1 >= num2 and num1 >= num3:
    print(num1, "is the largest number")
elif num2 >= num1 and num2 >= num3:
    print(num2, "is the largest number")
else:
    print(num3, "is the largest number")



# 3. Palindrome Number: Check whether a given number is a palindrome 

num=123
temp=num
reverse=0
while num>0:
    digit=num%10
    reverse=reverse*10+digit
    num=num//10

if temp==reverse:
    print(temp,"is a palindrome number")
else:
    print(temp, "is not a palindrome number")



# 4. Armstrong Number: Check whether a given number is an Armstrong number.

num=153
sum=0
temp=num
num_digits=len(str(num))

while temp>0:
    digit=temp%10
    sum+=digit**num_digits
    temp//=10

if num==sum:
    print(num,"is an Armstrong number")
else:
    print(num,"is not an Armstrong number")



# 5. Fibonacci Series: Print the Fibonacci series up to N terms.

num=10
a=0
b=1
print("Fibonacci series up to", num, "terms:")
for i in range(num):
    print(a, end=" ")
    c = a + b
    a = b
    b = c



# 6. Find Largest Element: Find the largest element from a list without using max().

numbers = [10, 45, 20, 89, 32]
largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i
print("\nLargest element is:", largest)



#7. Find Second Largest: Find the second-largest element from a list without using sort().

numbers = [10, 45, 20, 89, 32]
largest = second_largest = float('-inf')

for i in numbers:
    if i > largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i

print("Second largest element is:", second_largest)



# 8. Remove Duplicates: Remove duplicate elements from a list without using set().

numbers = [10, 20, 30, 20, 40, 10, 50]
new_list = []
for i in numbers:
    if i not in new_list:
        new_list.append(i)

print("List after removing duplicates:", new_list)



# 9. Separate Even and Odd: Create two separate lists containing even and odd numbers from the original list.

numbers = [10, 15, 20, 25, 30, 35, 40, 45]
even = []
odd = []

for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even numbers:", even)
print("Odd numbers:", odd)



# 10. Find Missing Number: Find the missing number from a list containing numbers from 1 to N.

numbers = [1, 2, 3, 5, 6]
n = 6
for i in range(1, n + 1):
    if i not in numbers:
        print("Missing number is:", i)



# 11. Find Largest and Smallest: Find the largest and smallest elements from a tuple without using max() and min().

numbers = (10, 45, 20, 89, 32)
largest = numbers[0]
smallest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i
    if i < smallest:
        smallest = i

print("Largest element is:", largest)
print("Smallest element is:", smallest)



# 12. Count Element Occurrences: Count how many times a particular element appears in a tuple without using the count() method.

numbers=(10, 20, 10, 30, 10, 40)
search=10
count = 0

for i in numbers:
    if i == search:
        count = count + 1

print("Element", search, "appears", count, "times")

# 13. Find Common Elements: Find common elements between two lists using sets.

list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

set1 = set(list1)
set2 = set(list2)
common = set1 & set2

print("Common elements:", common)
