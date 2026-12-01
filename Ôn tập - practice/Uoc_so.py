import math
n = int(input())
a = list(map(int, input().split()))
memo = {}
max_uoc = -1
ans = a
for x in a:
    if x not in memo:
        count = 0
        for i in range(1, math.isqrt(x) + 1):
            if x % i == 0:
                if i * i == x:
                    count += 1
                else:
                    count += 2
        memo[x] = count

    if memo[x] > max_uoc:
        max_uoc = memo[x]
        ans = x
print(ans)
