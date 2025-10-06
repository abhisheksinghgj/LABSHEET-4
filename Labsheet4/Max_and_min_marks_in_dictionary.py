students = {'John': 85, 'Alice': 92, 'Bob': 78}
max_name, min_name = list(students.keys())[0], list(students.keys())[0]
for name in students:
    if students[name] > students[max_name]:
        max_name = name
    if students[name] < students[min_name]:
        min_name = name
print("Highest:", max_name, students[max_name])
print("Lowest :", min_name, students[min_name])
