# 1. Create a set with 5 fruits
fruits = {"apple", "banana", "mango", "orange", "grapes"}
print(fruits)

print("-----")

# 2. Check if "lotus" exists
flowers = {"rose", "lotus", "lily"}
print("lotus" in flowers)

print("-----")

# 3. Find length of set
items = {"pen", "pencil", "eraser", "marker"}
print(len(items))

print("-----")

# 4. Add "grapes"
fruits = {"apple", "banana", "cherry"}
fruits.add("grapes")
print(fruits)

print("-----")

# 5. Add multiple items using update()
vegetables = {"onion", "tomato"}
vegetables.update(["carrot", "potato"])
print(vegetables)

print("-----")

# 6. Remove "banana" using remove() and discard()
fruits = {"apple", "banana", "cherry"}

fruits.remove("banana")
print("After remove:", fruits)

fruits.add("banana")
fruits.discard("banana")
print("After discard:", fruits)

print("-----")

# 7. Join two sets
set1 = {"red", "blue"}
set2 = {"green", "yellow"}
print(set1.union(set2))

print("-----")

# 8. Intersection
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a.intersection(b))

print("-----")

# 9. Difference
x = {10, 20, 30, 40}
y = {30, 40, 50}
print(x.difference(y))

print("-----")

# 10. Symmetric difference
s1 = {"a", "b", "c"}
s2 = {"b", "c", "d"}
print(s1.symmetric_difference(s2))
