a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))
c = int(input("Nhap so nguyen c: "))

best = None
if a % 2 == 0:
    best = a
if b % 2 == 0:
    if best is None or b > best:
        best = b
if c % 2 == 0:
    if best is None or c > best:
        best = c

if best is None:
    print("Khong co so chan")
else:
    print(f"So chan lon nhat: {best}")
