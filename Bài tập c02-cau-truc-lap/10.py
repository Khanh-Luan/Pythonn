while True:
    n = int(input("Nhap mot so nguyen duong: "))
    if n > 0:
        break
    print("Khong hop le. Vui long nhap lai so nguyen duong!")

tong = 0
tam = n
while tam > 0:
    tong += tam % 10
    tam //= 10

print(f"Tong cac chu so la: {tong}")
