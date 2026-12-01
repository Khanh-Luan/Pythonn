while True:
    n = float(input("Nhap vao so duong: "))
    if n > 0:
        break
    print("So nhap vao khong hop le. Vui long nhap lai!")

if n.is_integer():
    print(int(n))
else:
    print(n)
