keys = list(map(str.strip, input("Nhap cac key (cach nhau bang dau cach): ").split()))
vals = list(map(int, input("Nhap cac value nguyen (cach nhau bang dau cach): ").split()))

mydict = {}
for i in range(min(len(keys), len(vals))):
    mydict[keys[i]] = vals[i]

tong = 0
for v in mydict.values():
    tong += v

print("Dictionary:", mydict)
print("Tong cac value:", tong)
