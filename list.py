marks_list=[40,65,70,98,86,50,95,70]

marks_list.append(55)
print(marks_list)

marks_list.insert(0,100)
print(marks_list)

marks_list.extend([20,30])
print(marks_list)

marks_list.copy()
print(marks_list)

print(marks_list.count(70))

print(marks_list.index(70))

print(marks_list.pop(2))

marks_list.reverse()
print(marks_list)

marks_list.remove(50)
print(marks_list)

marks_list.sort()
print(marks_list)

marks_list.clear()
print(marks_list)

print(len(marks_list))
print(min(marks_list))
print(max(marks_list))
print(sum(marks_list))

print(marks_list)
print(marks_list[1:4])
print(marks_list[:3])
print(marks_list[3:])
print(marks_list[::-1])

for x in marks_list:
    print(x)

for x in range(len(marks_list)):
    print(marks_list[x])

x=0
while x < len(marks_list):
    print(marks_list[x])
    x+=1



