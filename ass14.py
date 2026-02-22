# 1. Division by Zero
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Result:", a / b)
except ZeroDivisionError:
    print("Error: Cannot divide by zero")


# 2. Invalid Integer Input
try:
    num = int(input("Enter a number: "))
    print("You entered:", num)
except ValueError:
    print("Error: Invalid integer input")


# 3. String to Integer Conversion
try:
    x = int("abc")
    print(x)
except ValueError:
    print("Invalid conversion")


# 4. List Index Error
my_list = [10, 20, 30, 40, 50]
try:
    index = int(input("Enter index: "))
    print("Value:", my_list[index])
except IndexError:
    print("Error: Index out of range")


# 5. Dictionary Key Error
data = {"name": "Selva", "age": 22, "city": "Chennai"}
try:
    key = input("Enter key: ")
    print("Value:", data[key])
except KeyError:
    print("Error: Key not found")


# 6. File Not Found
try:
    file = open("student.txt", "r")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("Error: File not found")


# 7. Type Error
try:
    result = 10 + "20"
    print(result)
except TypeError:
    print("Cannot add int and string")


# 8. Negative Age Validation
try:
    age = int(input("Enter your age: "))
    if age < 0:
        raise ValueError("Age cannot be negative")
    print("Your age is:", age)
except ValueError as e:
    print("Error:", e)


# 9. try-except-else
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
except (ValueError, ZeroDivisionError) as e:
    print("Error:", e)
else:
    print("Result:", result)


# 10. Continuous Input Until Valid
while True:
    try:
        num = int(input("Enter a valid integer: "))
        print("You entered:", num)
        break
    except ValueError:
        print("Invalid input. Please try again.")

