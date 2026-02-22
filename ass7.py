# 1. Create a tuple with 5 city names
cities = ("Chennai", "Madurai", "Coimbatore", "Trichy", "Salem")
print(cities)

print("-----")

# 2. Access the 3rd element
colors = ("red", "blue", "green", "yellow")
print(colors[2])

print("-----")

# 3. Print last item using negative indexing
flowers = ("rose", "lotus", "lily")
print(flowers[-1])

print("-----")

# 4. Slice the tuple to get (30, 40, 50)
nums = (10, 20, 30, 40, 50, 60)
print(nums[2:5])

print("-----")

# 5. Check if "apple" exists
fruits = ("mango", "banana", "apple")
print("apple" in fruits)

print("-----")

# 6. Find length of tuple
values = (100, 200, 300, 400)
print(len(values))

print("-----")

# 7. Tuple with single item
single = ("python",)
print(single)
print(type(single))

print("-----")

# 8. Convert list to tuple
lst = [1, 2, 3, 4]
tup = tuple(lst)
print(tup)

print("-----")

# 9. Convert tuple to list, modify, convert back
vehicles = ("car", "bike", "bus")
temp = list(vehicles)
temp[1] = "train"
vehicles = tuple(temp)
print(vehicles)

print("-----")

# 10. Join two tuples
t1 = (1, 2, 3)
t2 = (4, 5, 6)
print(t1 + t2)

print("-----")

# 11. Multiply tuple
nums = (10, 20)
print(nums * 3)

print("-----")

# 12. Unpack tuple
items = ("pen", "pencil", "eraser")
a, b, c = items
print(a)
print(b)
print(c)

print("-----")

# 13. Print elements using for loop
animals = ("dog", "cat", "cow")
for i in animals:
    print(i)

print("-----")

# 14. Count occurrences of 5
numbers = (1, 5, 7, 5, 9, 5, 11)
print(numbers.count(5))

print("-----")

# 15. Find index of first "blue"
colors = ("red", "blue", "green", "blue", "yellow")
print(colors.index("blue"))
