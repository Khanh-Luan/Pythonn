THUE_SUAT = 0.1
don_gia = int(input("Nhập đơn giá: "))
so_luong = int(input("Nhập số lượng: "))
tong_tien_truoc_thue = don_gia * so_luong
tien_thue = tong_tien_truoc_thue * THUE_SUAT
tong_tien_sau_thue = tong_tien_truoc_thue + tien_thue
print(f"Tổng tiền trước thuế: {don_gia:.0f}*{so_luong:.0f}={tong_tien_truoc_thue:.0f}")
print(f"Tiền thuế: {tien_thue:.0f}")
print(f"Tổng tiền sau thuế: {tong_tien_sau_thue:.0f}")
