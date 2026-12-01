a = float(input("Nhap so thu 1: "))
b = float(input("Nhap so thu 2: "))
c = float(input("Nhap so thu 3: "))
d = float(input("Nhap so thu 4: "))
e = float(input("Nhap so thu 5: "))

# Tim max
max_val = a
if b > max_val:
    max_val = b
if c > max_val:
    max_val = c
if d > max_val:
    max_val = d
if e > max_val:
    max_val = e

# Tim min
min_val = a
if b < min_val:
    min_val = b
if c < min_val:
    min_val = c
if d < min_val:
    min_val = d
if e < min_val:
    min_val = e

print(f"Gia tri lon nhat (max): {max_val}")
print(f"Gia tri nho nhat (min): {min_val}")
