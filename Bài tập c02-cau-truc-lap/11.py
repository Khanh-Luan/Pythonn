tong_duong = 0

while True:
    n = int(input("Nhap so (nhap 0 de ket thuc): "))
    if n == 0:
        break
    if n > 0:
        tong_duong += n

print(tong_duong)
