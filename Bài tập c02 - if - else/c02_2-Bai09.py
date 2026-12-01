x = float(input("Nhap so thuc x: "))

if x > 0:
    fx = x**2 + 3 * x + 5
else:
    fx = -(x**2) - 3 * x - 5

print(f"Gia tri f({x}) = {fx}")
