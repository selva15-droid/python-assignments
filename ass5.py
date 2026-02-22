# 1. Create strings using single, double, and triple quotes
s1 = 'Hello'
s2 = "World"
s3 = """Welcome to Python"""
print(s1)
print(s2)
print(s3)

print("-----")

# 2. Join "Good" and "Morning"
a = "Good"
b = "Morning"
print(a + " " + b)

print("-----")

# 3. Print "I love Python" three times
print("I love Python " * 3)

print("-----")

# 4. First, third, and last characters
word = "DYNAMIC LANGUAGE"
print("First:", word[0])
print("Third:", word[2])
print("Last:", word[-1])

print("-----")

# 5. Extract "GRAM" from "PROGRAMMING"
text = "PROGRAMMING"
print(text[3:7])

print("-----")

# 6. Reverse the string "HELLO"
s = "HELLO"
print(s[::-1])

print("-----")

# 7. Length of "STRING FUNCTIONS"
text = "STRING FUNCTIONS"
print(len(text))

print("-----")

# 8. Check alphanumeric
print("Python3".isalnum())

print("-----")

# 9. Check only alphabets
print("Python!".isalpha())

print("-----")

# 10. Check digits
print("12345".isdigit())
print("12.34".isdigit())

print("-----")

# 11. Convert to lowercase and uppercase
text = "Hello World"
print(text.lower())
print(text.upper())

print("-----")

# 12. Remove spaces using strip()
text = "   Python   "
print(text.strip())

print("-----")

# 13. Replace Java with Python
text = "Java is fun"
print(text.replace("Java", "Python"))

print("-----")

# 14. Split string
text = "apple,banana,cherry"
print(text.split(","))

print("-----")

# 15. Title case and swap case
text = "welcome to python"
title_text = text.title()
print(title_text)
print(title_text.swapcase())
