while True:
    ly_thuyet = float(input("Nhap diem ly thuyet [0..10]: "))
    if 0 <= ly_thuyet <= 10:
        break
    print("Diem ly thuyet khong hop le. Vui long nhap lai!")

while True:
    thuc_hanh = float(input("Nhap diem thuc hanh [0..10]: "))
    if 0 <= thuc_hanh <= 10:
        break
    print("Diem thuc hanh khong hop le. Vui long nhap lai!")

dtb = (ly_thuyet + thuc_hanh) / 2
print(f"Diem trung binh cong: {dtb}")
