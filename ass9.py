# 1. Student details (your info)
student = {
    "name": "Selva",
    "age": 21,
    "course": "Python Full Stack"
}
print(student)

print("-----")

# 2. Access only name
print(student["name"])

print("-----")

# 3. Using get() method
print(student.get("course"))

print("-----")

# 4. Update year (example: current learning year)
student["year"] = 2026
print(student)

print("-----")

# 5. Add new key (skill)
student["skill"] = "Backend Development"
print(student)

print("-----")

# 6. Remove age
student.pop("age")
print(student)

print("-----")

# 7. Print all keys
print(student.keys())

print("-----")

# 8. Print all values using loop
for value in student.values():
    print(value)

print("-----")

# 9. Copy dictionary
student_copy = student.copy()
print(student_copy)

print("-----")

# 10. Multiple students (realistic example)
students = {
    "Student1": {"name": "Selva", "age": 21},
    "Student2": {"name": "Arun", "age": 22}
}
print(students)
