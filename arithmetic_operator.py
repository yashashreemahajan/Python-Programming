#Calculate the total price of 5 notebooks if one notebook costs a‚40.
notebook_price=40
total_price=notebook_price*5
print("Total price of 5 notebooks is: ", total_price)

#Calculate the remaining balance after spending a‚350 from a‚1,000.
total_amt=1000
spent_amt=350
remaining_balance=total_amt-spent_amt
print("\nRemaining balance is: ", remaining_balance)

#Calculate the area of a rectangle with length 15 and width 8.
length=15
width=8
area = length*width
print("\nArea of rectangle of length 15 and width 8 is: ", area)

#Divide 57 chocolates equally among 6 students and display the quotient and remainder.
chocolates=57
students=6
quotient=chocolates/students
remainder=chocolates%students
print("\nQuotient is: ", quotient)
print("Remainder is: ", remainder)

#Calculate the square and cube of a number.
num=int(input("\nEnter a number:"))
square=num**2
cube=num**3
print("Square of the" , num, "is: " , square)
print("Cube of the" , num, "is: " , cube)

#Convert a total number of minutes, such as 135, into hours and remaining minutes using // and %.
total_minutes=135
hours=total_minutes//60
remaining_minutes=total_minutes%60
print("\nTotal minutes: ", total_minutes)
print("Hours: ", hours)
print("Remaining minutes: ", remaining_minutes)

#Calculate the average of three numbers using arithmetic operators.
num1=int(input("\nEnter first number: "))
num2=int(input("Enter second number: "))
num3=int(input("Enter third number: "))
average=(num1+num2+num3)/3
print("Average of the three numbers", num1, ",", num2, "and", num3, "is: ", average)


a=5
b=2
c=3
print("\nAddition of",a,",",b,"and",c,"is:",a+b+c)
print("Subtraction of",a,",",b,"and",c,"is:",a-b-c)
print("Multiplication of",a,",",b,"and",c,"is:",a*b*c)
print("Division of",a,",",b,"and",c,"is:",a/b/c)
print("Modulus of",a,",",b,"and",c,"is:",a%b%c)
print("Floor Division of",a,",",b,"and",c,"is:",a//b//c)
print("Exponentiation of",a,",",b,"and",c,"is:",a**b**c)


x = -15 // 4
y = -15 % 4
print(x, y)
