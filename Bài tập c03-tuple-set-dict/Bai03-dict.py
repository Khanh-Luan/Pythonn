while True:
    n = int(input("Nhap so nguyen duong n: "))
    if n >= 1:
        break
    print("Vui long nhap n >= 1!")

mydict = {}
for i in range(1, n + 1):
    mydict[i] = i * i

print(mydict)
