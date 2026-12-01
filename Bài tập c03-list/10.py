lst = list(map(int, input().split()))
n = len(lst)

for i in range(n - 1):
    if lst[i] < 0:
        for j in range(i + 1, n):
            if lst[j] < 0 and lst[i] < lst[j]:
                lst[i], lst[j] = lst[j], lst[i]

print(lst)