while True:
    n = int(input("Nhap so nguyen duong N: "))
    if n > 0:
        break
    print("Vui long nhap so nguyen duong!")

ds_nguyen_to = []
so = 2

while len(ds_nguyen_to) < n:
    la_snt = True
    for i in range(2, int(so**0.5) + 1):
        if so % i == 0:
            la_snt = False
            break
    if la_snt:
        ds_nguyen_to.append(so)
    so += 1

print(f"{n} so nguyen to dau tien la:", ds_nguyen_to)
