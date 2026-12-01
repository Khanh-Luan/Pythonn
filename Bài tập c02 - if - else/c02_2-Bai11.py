a = int(input("Nhap so nguyen duong a: "))
b = int(input("Nhap so nguyen duong b: "))

if a % 2 == 0 and b % 2 == 0:
    print("a va b la 2 so chan")
elif (a % 2 == 0 and b % 2 != 0) or (a % 2 != 0 and b % 2 == 0):
    print("chi co mot so chan")
else:
    print("a, b la hai so le")
