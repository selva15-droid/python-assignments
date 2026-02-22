# 1. Print numbers from 1, but stop when number becomes 5
i = 1
while i <= 10:
    if i == 5:
        break
    print(i)
    i += 1

print("----")

# 2. Print numbers from 1 to 5, skip 3
i = 1
while i <= 5:
    if i == 3:
        i += 1
        continue
    print(i)
    i += 1

print("----")

# 3. Print only odd numbers from 1 to 10
i = 1
while i <= 10:
    if i % 2 != 0:
        print(i)
    i += 1

print("----")

# 4. Print numbers starting from 2, increase by 2, stop when > 10
i = 2
while i <= 10:
    print(i)
    i += 2

print("----")

# 5. Start from 5 and decrease, stop when number becomes negative
i = 5
while i >= 0:
    print(i)
    i -= 1
