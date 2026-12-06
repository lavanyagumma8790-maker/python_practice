marks = [78, 45, 90, 67, 90, 55, 78, 82, 45, 90]

# 1. Find highest
highest = marks[0]

for i in marks:
    if i > highest:
        highest = i

# 2. Find lowest
lowest = marks[0]

for i in marks:
    if i < lowest:
        lowest = i

# 3. Find second highest
second = marks[0]

for i in marks:
    if i > second and i < highest:
        second = i

# 4. Count students who scored 90
count = 0

for i in marks:
    if i == 90:
        count += 1

# 5. Remove duplicates without using set()
unique = []

for i in marks:
    if i not in unique:
        unique.append(i)

print(f"Highest mark: {highest}")
print(f"Lowest mark: {lowest}")
print(f"Second highest mark: {second}")
print(f"Students who scored 90: {count}")
print(f"Marks without duplicates: {unique}")