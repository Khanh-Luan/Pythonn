dem_am = 0

while True:
    n = int(input("Nhap so nguyen (nhap 0 de ket thuc): "))
    if n == 0:
        break
    if n < 0:
        dem_am += 1

print(f"Co {dem_am} so am")
