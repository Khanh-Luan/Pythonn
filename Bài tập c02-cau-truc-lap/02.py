import math

n = int(input("Nhap mot so nguyen: "))

if n < 0:
    print(0)
else:
    can = int(math.isqrt(n))
    if can * can == n:
        print("Yes")
    else:
        scp_duoi = can * can
        scp_tren = (can + 1) * (can + 1)
        if (n - scp_duoi) <= (scp_tren - n):
            print(scp_duoi)
        else:
            print(scp_tren)
