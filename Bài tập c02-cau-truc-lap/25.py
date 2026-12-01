x = float(input("Nhap so x: "))

if x < 0:
    print("Khong the tinh can bac hai cua so am.")
elif x == 0:
    print("Can bac hai cua 0 la: 0")
else:
    guess = x / 2
    while abs(guess * guess - x) > 10**-12:
        guess = (guess + x / guess) / 2
    print(f"Can bac hai cua {x} la: {guess}")
