n = int(input())
students = {}

for _ in range(n):
    student_id, name, major, gpa = input().split()
    students[student_id] = [name, major, float(gpa)]

for student_id, info in students.items():
    print(f"{student_id}: {info}")