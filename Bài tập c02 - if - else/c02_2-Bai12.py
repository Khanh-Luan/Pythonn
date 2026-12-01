a = int(input("Nhap so nguyen a: "))
while True:
    b = int(input("Nhap so nguyen b: "))
    if b != 0:
        break
    print("Nhap lai b (b phai khac 0)")

if a % b == 0:
    print(f"{a} la boi so cua {b}")
else:
    print(f"{a} la KHONG boi so cua {b}")
