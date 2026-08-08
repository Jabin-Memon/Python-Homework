# Question 2: Top 3 Performers

print("*"*10, "Top 3 Performers", "*"*10)

students = []

number_students = int(input("Enter number of students: "))

while number_students > 0:
    name = input("Enter student name: ")
    marks = int(input("Enter student marks: "))

    students.append([name, marks])

    number_students -= 1




for i in range(1, len(students)):
    key = students[i]
    j = i - 1

    while j >= 0 and students[j][1] < key[1]:
        students[j + 1] = students[j]
        j -= 1

    students[j + 1] = key


print("\nTop 3 Performers")

for i in range(min(3, len(students))):
    print(i + 1, ".", students[i][0], "-", students[i][1])