a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))
c = int(input("Nhap so nguyen c: "))

if (b <= a <= c) or (c <= a <= b):
    second = a
elif (a <= b <= c) or (c <= b <= a):
    second = b
else:
    second = c

print(f"So lon nhi la: {second}")
