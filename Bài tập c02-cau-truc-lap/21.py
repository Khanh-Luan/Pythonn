ds = [12, 25, 7, 40, 15, 33, 50, 8, 45]
print("List ban dau:", ds)

max_chia_het_5 = None
for x in ds:
    if x % 5 == 0:
        if max_chia_het_5 is None or x > max_chia_het_5:
            max_chia_het_5 = x

if max_chia_het_5 is None:
    print("Khong co phan tu nao chia het cho 5.")
else:
    print(f"Phan tu chia het cho 5 lon nhat la: {max_chia_het_5}")
