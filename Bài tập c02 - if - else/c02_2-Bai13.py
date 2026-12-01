a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))
c = int(input("Nhap so nguyen c: "))

min_duong = None

if a > 0:
    min_duong = a
if b > 0:
    if min_duong is None or b < min_duong:
        min_duong = b
if c > 0:
    if min_duong is None or c < min_duong:
        min_duong = c

if min_duong is not None:
    print(f"Gia tri duong nho nhat: {min_duong}")
else:
    print("Khong co gia tri duong")
