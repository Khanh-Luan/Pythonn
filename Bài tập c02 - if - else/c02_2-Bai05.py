a = float(input("Nhap so thuc a: "))
b = float(input("Nhap so thuc b: "))
c = float(input("Nhap so thuc c: "))

print("Cac so co tri tuyet doi nho hon 10 la:")
found = False

if abs(a) < 10:
    print(a)
    found = True
if abs(b) < 10:
    print(b)
    found = True
if abs(c) < 10:
    print(c)
    found = True

if not found:
    print("Khong co so nao co tri tuyet doi nho hon 10")
