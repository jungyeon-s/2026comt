n = int(input())
k = int(input())
a = 1
count = 0

while a <= n:
    if a % k == 0:
        count += 1
    a += 1

print(count)
