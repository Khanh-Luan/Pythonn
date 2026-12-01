while True:
    n = int(input("Nhap mot so nguyen duong: "))
    if n > 0:
        break
    print("Vui long nhap so nguyen duong!")

dem_7 = 0
tam = n
while tam > 0:
    if tam % 10 == 7:
        dem_7 += 1
    tam //= 10

print(f"Co {dem_7} so 7")
