import math

chu_vi = 0.0

x_dau = float(input("Enter the first x-coordinate: "))
y_dau = float(input("Enter the first y-coordinate: "))

x_truoc = x_dau
y_truoc = y_dau

while True:
    nhap_x = input("Enter the next x-coordinate (blank to quit): ")
    if nhap_x.strip() == "":
        break
    x = float(nhap_x)
    y = float(input("Enter the next y-coordinate: "))

    khoang_cach = math.sqrt((x - x_truoc) ** 2 + (y - y_truoc) ** 2)
    chu_vi += khoang_cach

    x_truoc = x
    y_truoc = y

khoang_cach_cuoi = math.sqrt((x_dau - x_truoc) ** 2 + (y_dau - y_truoc) ** 2)
chu_vi += khoang_cach_cuoi

print(f"The perimeter of that polygon is {chu_vi}")
