keys1 = list(map(str.strip, input("Nhap cac key cua dict1 (cach nhau bang dau cach): ").split()))
vals1 = list(map(int, input("Nhap cac value cua dict1 (cach nhau bang dau cach): ").split()))

dict1 = {}
for i in range(min(len(keys1), len(vals1))):
    dict1[keys1[i]] = vals1[i]

keys2 = list(map(str.strip, input("Nhap cac key cua dict2 (cach nhau bang dau cach): ").split()))
vals2 = list(map(int, input("Nhap cac value cua dict2 (cach nhau bang dau cach): ").split()))

dict2 = {}
for i in range(min(len(keys2), len(vals2))):
    dict2[keys2[i]] = vals2[i]

dict3 = dict1.copy()
dict3.update(dict2)

print("dict1 =", dict1)
print("dict2 =", dict2)
print("dict3 =", dict3)
