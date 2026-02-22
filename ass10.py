# 1. Function to print sum (without return)
def print_sum(a, b):
    print("Sum =", a + b)

print_sum(10, 20)

print("-----")

# 2. Function using positional arguments
def travel(source, destination, distance):
    print("Source:", source)
    print("Destination:", destination)
    print("Distance:", distance, "km")

travel("Chennai", "Bangalore", 350)

print("-----")

# 3. Function using keyword arguments
def student_enrollment(name, age, phone, course):
    print("Name:", name)
    print("Age:", age)
    print("Phone:", phone)
    print("Course:", course)

student_enrollment(
    name="Selva",
    age=21,
    phone="9876543210",
    course="Python Full Stack"
)

print("-----")

# 4. Function using default arguments
def employee_details(emp_name="Not Given",
                     emp_role="Trainee",
                     emp_salary=15000):
    print("Name:", emp_name)
    print("Role:", emp_role)
    print("Salary:", emp_salary)

employee_details()
employee_details("Arun", "Developer", 30000)

print("-----")

# 5. Function using *args
def find_total(*numbers):
    return sum(numbers)

print("Total:", find_total(10, 20, 30, 40))

print("-----")

# 6. Function using **kwargs
def profile(**details):
    for key, value in details.items():
        print(key, ":", value)

profile(name="Selva", age=21, city="Chennai", skill="Python")
