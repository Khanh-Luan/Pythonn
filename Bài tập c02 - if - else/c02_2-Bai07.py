import math

year = int(input("Nhap nam: "))

# Cong thuc tinh thu cua ngay 1 thang 1
day_of_the_week = (year + math.floor((year - 1) / 4) - math.floor((year - 1) / 100) + math.floor((year - 1) / 400)) % 7

if day_of_the_week == 0:
    thu = "Chu Nhat"
elif day_of_the_week == 1:
    thu = "Thu Hai"
elif day_of_the_week == 2:
    thu = "Thu Ba"
elif day_of_the_week == 3:
    thu = "Thu Tu"
elif day_of_the_week == 4:
    thu = "Thu Nam"
elif day_of_the_week == 5:
    thu = "Thu Sau"
else:
    thu = "Thu Bay"

print(f"Ngay 1 thang 1 nam {year} la: {thu}")
