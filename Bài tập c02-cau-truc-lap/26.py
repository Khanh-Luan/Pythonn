chuoi_nhi_phan = input("Nhap chuoi so nhi phan: ").strip()

thap_phan = 0
for bit in chuoi_nhi_phan:
    thap_phan = thap_phan * 2 + int(bit)

print(f"So thap phan tuong ung la: {thap_phan}")
