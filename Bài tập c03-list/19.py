n = int(input("Nhap gia tri N: "))
s = list(map(int, input("Nhap danh sach cac menh gia dong xu S: ").split()))

# Loai bo cac dong xu trùng lap va sap xep tang dan
s = sorted(list(set(s)))

# Quy hoach dong: dp[i] luu danh sach cac cach doi cho so tien i
dp = [[] for _ in range(n + 1)]
dp[0] = [[]]

for xu in s:
    if xu <= 0:
        continue
    for tien in range(xu, n + 1):
        for cach in dp[tien - xu]:
            dp[tien].append(cach + [xu])

cac_nghiem = dp[n]
print(f"Co {len(cac_nghiem)} nghiem:", end=" ")
if cac_nghiem:
    chuoi_nghiem = [
        "{ " + ", ".join(map(str, nghiem)) + " }" for nghiem in cac_nghiem
    ]
    print(", ".join(chuoi_nghiem))
else:
    print("Khong co cach doi nao.")
