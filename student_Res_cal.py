import matplotlib. pyplot as plt

name = input("Enter the name of student: ")

sub1, sub2, sub3, sub4, sub5 = map(float, input("Enter marks for 5 subject: ").split())

total = sub1 + sub2 + sub3 + sub4 + sub5

perc = total / 500 * 100

'''if perc >= 35:
    result = "Pass"
else:
    result = "Fail"

print("*** STUDENT RESULT CALCY ***")
print("Student Name:", name)
print("Total:", total)
print("Percentage:", perc)
print("Result:", result)
'''


x = [sub1, sub2, sub3, sub4, sub5]

y = ["math", "Eng", "Marathi", "Hindi", "History"]

plt.plot(x,y)

plt.show() 