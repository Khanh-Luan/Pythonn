cau = input("Nhap mot cau: ")

tap_chu_cai = set()
for ky_tu in cau:
    if ky_tu.isalpha():
        tap_chu_cai.add(ky_tu)
print(tap_chu_cai)

ds_chu_cai = list(tap_chu_cai)
ds_chu_cai.sort()
print(ds_chu_cai)

ket_qua = {}
for ch in ds_chu_cai:
    dem = 0
    for ky_tu in cau:
        if ky_tu == ch:
            dem += 1
    ket_qua[ch] = dem
print(ket_qua)

print("So lan xuat hien cua cac chu cai:")
for ch, so_lan in ket_qua.items():
    print(f"'{ch}': {so_lan} lan")
