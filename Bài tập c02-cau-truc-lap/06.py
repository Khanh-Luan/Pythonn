while True:
    thang = int(input("Nhap thang trong nam (1-12): "))
    if 1 <= thang <= 12:
        break
    print("Thang khong hop le. Vui long nhap lai!")

if thang in (1, 2, 3):
    print("Mua xuan")
elif thang in (4, 5, 6):
    print("Mua ha")
elif thang in (7, 8, 9):
    print("Mua thu")
else:
    print("Mua dong")
