list = [1, 34, 35,67,87]
target = 34
for i in range(len(list)):
    if list[i] == target:
        print("element found at index:",i)
        break
else:
    print("element not found")
        