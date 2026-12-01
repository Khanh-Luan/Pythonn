n = int(input())
a = []
for i in range(n):
    so_thuc = float(input())
    a.append(so_thuc)
tong = sum(a)
trung_binh_cong = tong / n
print(trung_binh_cong)