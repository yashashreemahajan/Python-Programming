grade = input("Enter your grade (A, B, C, D, F): ")
match grade:
    case "A":
        print("Excellent")
    case "B":
        print("Very Good")
    case "C":
        print("Good")
    case "D":
        print("Needs Improvement")
    case "F":
        print("Fail")
    case _:
        print("Invalid Grade")




quarter = int(input("Enter quarter number (1-4): "))

match quarter:
    case 1:
        print("January, February, March")
    case 2:
        print("April, May, June")
    case 3:
        print("July, August, September")
    case 4:
        print("October, November, December")
    case _:
        print("Invalid Quarter")