# Tính tiền hóa đơn siêu thị
def tinh_hoa_don(gio_hang):
    tong = 0
    for ten, gia, so_luong in gio_hang:
        tong += gia * so_luong

    if tong > 500000:
        tong = tong * 0.9

    return round(tong)

gio_hang = [("Laptop", 20000000, 1)]
print (tinh_hoa_don(gio_hang))