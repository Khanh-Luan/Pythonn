ds = [4, 12, 7, 25, 9, 18, 3, 30]
print("List ban dau:", ds)

a = float(input("Nhap so thuc A: "))

ds_moi = []
for x in ds:
    if x <= a:
        ds_moi.append(x)

ds = ds_moi
print(f"List sau khi xoa cac phan tu lon hon {a}:", ds)
