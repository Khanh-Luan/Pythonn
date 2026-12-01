while True:
    a = list(map(str.strip, input("Nhap danh sach a (key, cach nhau bang dau cach): ").split()))
    b = list(map(str.strip, input("Nhap danh sach b (value, cach nhau bang dau cach): ").split()))
    if len(a) == len(b):
        break
    print("Hai danh sach phai co cung so luong phan tu! Vui long nhap lai.")

mydict = {}
for i in range(len(a)):
    mydict[a[i]] = b[i]

print("mydict =", mydict)
