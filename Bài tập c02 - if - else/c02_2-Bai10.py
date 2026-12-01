a = float(input("Nhap so a: "))
b = float(input("Nhap so b: "))
c = float(input("Nhap so c: "))
d = float(input("Nhap so d: "))
e = float(input("Nhap so e: "))

so_am = 0
so_duong = 0
so_khong = 0

for num in [a, b, c, d, e]:
    if num > 0:
        so_duong += 1
    elif num < 0:
        so_am += 1
    else:
        so_khong += 1

print(f"So luong so duong: {so_duong}")
print(f"So luong so am: {so_am}")
print(f"So luong so bang 0: {so_khong}")
