import math

a = float(input("Nhap so thuc a: "))
b = float(input("Nhap so thuc b: "))
c = float(input("Nhap so thuc c: "))

# Phuong trinh bac hai: a*x^2 + b*x + c = 0
if a == 0:
    # Tro thanh phuong trinh bac nhat: b*x + c = 0
    if b != 0:
        x = -c / b
        print(f"Phuong trinh co mot nghiem duy nhat: x = {x}")
    elif b == 0 and c == 0:
        print("Phuong trinh co vo so nghiem")
    else:
        print("Phuong trinh vo nghiem")
else:
    delta = b**2 - 4 * a * c
    if delta < 0:
        print("Phuong trinh vo nghiem")
    elif delta == 0:
        x = -b / (2 * a)
        print(f"Phuong trinh co hai nghiem kep: x1 = x2 = {x}")
    else:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        print(f"Phuong trinh co hai nghiem phan biet: x1 = {x1}; x2 = {x2}")
