n = int(input("Nhap so nguyen N: "))

if n == 0:
    print("So 0 co vo so uoc so khac 0.")
else:
    print(f"Cac uoc so nguyen duong cua {n} la:", end=" ")
    for i in range(1, abs(n) + 1):
        if n % i == 0:
            print(i, end=" ")
    print()
