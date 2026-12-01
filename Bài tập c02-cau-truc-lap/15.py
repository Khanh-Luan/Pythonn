while True:
    chuoi_bit = input("Nhap chuoi nhi phan 8 bit (nhap khoang trang de thoat): ")
    if chuoi_bit.strip() == "":
        break

    if len(chuoi_bit) != 8 or (chuoi_bit.count("0") + chuoi_bit.count("1") != 8):
        print("Canh bao: Vui long nhap dung chuoi nhi phan gom 8 bit (chi chua 0 va 1)!")
    else:
        so_bit_1 = chuoi_bit.count("1")
        if so_bit_1 % 2 == 0:
            print("Bit parity (chan) la: 0")
        else:
            print("Bit parity (chan) la: 1")
