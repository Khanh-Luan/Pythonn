s = input("Nhap chuoi ky tu: ")

ket_qua = {"chu": 0, "so": 0}
for ky_tu in s:
    if ky_tu.isalpha():
        ket_qua["chu"] += 1
    elif ky_tu.isdigit():
        ket_qua["so"] += 1

print(f"so ky tu chu: {ket_qua['chu']}, so ky tu la so: {ket_qua['so']}")
