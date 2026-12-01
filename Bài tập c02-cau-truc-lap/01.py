while True:
    N = int(input())
    if 10000 <= N <= 99999:
        break
    print("khong hop le. Vui long nhap lai")

dem_so_chan = 0
dem_so_le = 0
while N > 0:
    chu_so = N % 10
    if chu_so % 2 == 0:
        dem_so_chan += 1
    else:
        dem_so_le += 1
    N //= 10
print(f"N co {dem_so_chan} so chan")
print(f"N co {dem_so_le} so le")