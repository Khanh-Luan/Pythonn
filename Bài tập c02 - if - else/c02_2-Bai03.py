year = int(input("Nhap nam: "))
if year % 4 == 0:
    if year % 400 == 0:
        print("Nam nhuan!")
    elif year % 100 == 0:
        print("Ko phai la nam nhuan!")
    else:
        print("Nam nhuan!")
else:
    print("Ko phai la nam nhuan!")
