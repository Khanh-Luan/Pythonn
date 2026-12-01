ds = [2, 5, 8, 12, 16, 23, 38]
print("List ban dau (da sap tang dan):", ds)

b = float(input("Nhap so thuc B can chen: "))

da_chen = False
for i in range(len(ds)):
    if b <= ds[i]:
        ds.insert(i, b)
        da_chen = True
        break

if not da_chen:
    ds.append(b)

print("List sau khi chen B:", ds)
