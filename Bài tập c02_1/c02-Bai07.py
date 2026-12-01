import math
a = int(input("Nhập a (a != 0): "))
b = int(input("Nhập b: "))
c = int(input("Nhập c: "))

delta = b**2-4*a*c

if delta >= 0:
    ket_qua = (- b + math.sqrt(delta))/(2*a)
    print(f"Giá trị của biểu thức là : {ket_qua}")
else:
    print("Biểu thức không xác định")