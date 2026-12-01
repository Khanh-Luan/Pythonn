while True:
    thu = int(input("Nhap thu trong tuan (1-7): "))
    if 1 <= thu <= 7:
        break
    print("Gia tri khong hop le. Vui long nhap lai!")

cac_thu = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}

print(cac_thu[thu])
