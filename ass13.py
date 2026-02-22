import random

print("------ RANDOM MODULE ------")

# Q1
print("1. Random integer (1–50):", random.randint(1, 50))

# Q2
print("2. Random float (0–1):", random.random())

# Q3
print("3. Random float (10–20):", random.uniform(10, 20))

# Q4
colors = ['red', 'blue', 'green']
print("4. Random color:", random.choice(colors))

# Q5
numbers = [1,2,3,4,5,6,7,8,9,10]
print("5. 3 Random numbers:", random.sample(numbers, 3))

# Q6
lst = [1,2,3,4,5]
random.shuffle(lst)
print("6. Shuffled list:", lst)

# Q7
print("7. Random even number:", random.randrange(2, 21, 2))

# Q8
print("8. Dice roll:", random.randint(1, 6))

# Q9
print("9. Coin toss:", random.choice(["Head", "Tail"]))

# Q10
print("10. 5 Random numbers:")
for i in range(5):
    print(random.randint(1, 100))
print('===========================')

import os

print("------ OS MODULE ------")

# Q1
print("1.Current Working Directory:")
print(os.getcwd())

# Q2
print("\n2.Files and Folders:")
print(os.listdir())

# Q3
if not os.path.exists("practice"):
    os.mkdir("practice")
    print("Folder 'practice' created")

# Q4
if os.path.exists("practice"):
    os.rmdir("practice")
    print("Folder 'practice' removed")

# Q5
if os.path.exists("old.txt"):
    os.rename("old.txt", "new.txt")
    print("File renamed")

# Q6
if os.path.exists("delete_me.txt"):
    os.remove("delete_me.txt")
    print("File deleted")

