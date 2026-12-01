while True:
    tu = int(input("Nhap tu so (nhap 0 de dung): "))
    mau = int(input("Nhap mau so (nhap 0 de dung): "))
    if tu == 0 or mau == 0:
        print("Ket thuc chuong trinh.")
        break
    print(f"Gia tri thap phan cua phan so {tu}/{mau} la: {tu / mau}")
