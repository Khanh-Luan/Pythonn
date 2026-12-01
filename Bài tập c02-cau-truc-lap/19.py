# Chuyen doi so thap phan thanh nhi phan (Cau 16 trang 19 / Cau 19)
q = int(input("Nhap so nguyen thap phan: "))
result = ""

while True:
    r = q % 2
    result = str(r) + result
    q = q // 2
    if q == 0:
        break

print(f"Chuoi bit nhi phan tuong ung la: {result}")
