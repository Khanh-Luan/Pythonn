max_val = None

while True:
    n = float(input("Nhap so (nhap 0 de ket thuc): "))
    if n == 0:
        break
    if max_val is None or n > max_val:
        max_val = n

if max_val is None:
    print("Khong co so nao duoc nhap.")
else:
    if max_val.is_integer():
        print(f"Gia tri lon nhat la: {int(max_val)}")
    else:
        print(f"Gia tri lon nhat la: {max_val}")
