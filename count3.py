n = 1005
count = 0

while n > 0:
    digit = n % 10
    if digit != 0:
        count += 1
    n //= 10

print(count)
#count digits in case zeroes present