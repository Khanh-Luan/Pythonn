while True:
    n = int(input("Nhap so luong hoc sinh: "))
    if n > 0:
        break
    print("So luong hoc sinh phai lon hon 0!")

mydict = {}
for i in range(n):
    ten = input(f"Nhap ten hoc sinh thu {i + 1}: ").strip()
    while True:
        diem = float(input(f"Nhap diem cua {ten} [0..10]: "))
        if 0 <= diem <= 10:
            break
        print("Diem phai nam trong doan [0..10]! Vui long nhap lai.")
    mydict[ten] = diem

print("Danh sach diem (mydict):", mydict)

thong_ke = {}
for diem in mydict.values():
    if diem in thong_ke:
        thong_ke[diem] += 1
    else:
        thong_ke[diem] = 1

cac_moc_diem = list(thong_ke.keys())
cac_moc_diem.sort(reverse=True)

print("Thong ke so luong hoc sinh dat cac moc diem:")
for moc in cac_moc_diem:
    print(f"Moc diem {moc}: {thong_ke[moc]} hoc sinh")
