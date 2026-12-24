a = [2, 7, 11, 15, 3, 6]
target = 9

for i in range(len(a)):
    for j in range(i+1, len(a)):
        total = a[i] + a[j]

        if total == target:
            print([i, j])