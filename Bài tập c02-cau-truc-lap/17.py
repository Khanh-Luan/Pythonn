while True:
    while True:
        n = int(input("Nhap so nguyen duong N: "))
        if n > 0:
            break
        print("N khong hop le. Vui long nhap lai!")

    max_le = None
    for i in range(n):
        so = int(input(f"Nhap so nguyen thu {i + 1}: "))
        if so % 2 != 0:
            if max_le is None or so > max_le:
                max_le = so

    if max_le is None:
        print("Khong co so le nao trong cac so vua nhap.")
    else:
        print(f"So le lon nhat la: {max_le}")

    tiep_tuc = input("Ban co muon tiep tuc khong? (nhan 'c' de tiep tuc): ")
    if tiep_tuc.lower() != "c":
        break
