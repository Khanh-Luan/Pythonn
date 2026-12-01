import math
s = input()
ds_so = []
so_tam = ""
for x in s + 'a':
    if x.isdigit():
        so_tam += x
    else:
        if so_tam != "":
            n = int(so_tam)
            if n >= 2:
                la_so_nguyen_to = True
                for i in range(2, math.isqrt(n) + 1):
                    if n % i == 0:
                        la_so_nguyen_to = False
                        break
                if la_so_nguyen_to and n not in ds_so:
                    ds_so.append(n)
            so_tam = ""
if len(ds_so) == 0:
    print(-1)
else:
    print(*ds_so)