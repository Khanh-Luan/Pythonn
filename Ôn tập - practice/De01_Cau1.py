# ==============================================================================
# DE THI THU MON: NHAP MON LAP TRINH PYTHON (IPPA233277)
# Pham vi: Chuong 1 -> het Chuong 3 (List, Tuple, Set, Dictionary)
# Quy dinh: Chi dung kien thuc trong slide (chua dung def, lambda, file, OOP)
#           Khuyen khich dung map khi nhap day du lieu.
# ==============================================================================
#
# CAU 1 (3.0 diem) - Vong lap, kiem tra dieu kien & xu ly List:
#
# Viet chuong trinh cho phep nguoi dung nhap vao mot so nguyen duong N
# (neu N <= 0 thi yeu cau nhap lai cho den khi hop le), sau do nhap danh sach
# gom N so nguyen (khuyen khich dung map). Thuc hien cac yeu cau sau:
#
# 1. (1.0 diem) Tim va in ra gia tri lon nhat (max) va gia tri nho nhat (min)
#    cung vi tri (chi so index tinh tu 0) dau tien cua chung trong danh sach
#    (khong su dung ham max(), min()).
# 2. (1.0 diem) Loc ra danh sach cac so nguyen to co trong danh sach ban dau
#    va tinh trung binh cong cua cac so nguyen to do (lam tron 2 chu so thap phan).
#    Neu khong co so nguyen to nao thi in ra thong bao "Khong co so nguyen to".
# 3. (1.0 diem) Sap xep truc tiep tren danh sach ban dau (khong tao danh sach
#    ket qua moi tach rieng vi tri) sao cho chi cac phan tu chan tang dan,
#    con cac phan tu le giu nguyen vi tri ban dau. In ra danh sach sau khi sap xep.
#
# Vi du minh hoa:
# - Test 1:
#   Input:
#     N = 7
#     Day so: 8 3 4 7 2 9 6
#   Output:
#     Max = 9 (vi tri: 5), Min = 2 (vi tri: 4)
#     Danh sach so nguyen to: [3, 7, 2], TBC = 4.00
#     Danh sach sau khi sap xep chan tang dan: [2, 3, 4, 7, 6, 9, 8]
#
# - Test 2 (truong hop bien):
#   Input:
#     N = 4
#     Day so: -4 0 1 9
#   Output:
#     Max = 9 (vi tri: 3), Min = -4 (vi tri: 0)
#     Khong co so nguyen to
#     Danh sach sau khi sap xep chan tang dan: [-4, 0, 1, 9]
# ==============================================================================
#                              BÀI LÀM
import math
while True:
    N = int(input())
    if N > 0:
        break
    print("Khong hop le. Vui long nhap lai")
a = list(map(int, input().split()))
# 1)
max_value = a[0]
max_index = 0
min_value = a[0]
min_index = 0
for i in range(1, N):
    if a[i] > max_value:
        max_value = a[i]
        max_index = i
    if a[i] < min_value:
        min_value = a[i]
        min_index = i
print(f"Max = {max_value} (vi tri: {max_index}), Min = {min_value} (vi tri: {min_index})")
# 2)
ds_so_nguyen_to = []
for x in a:
    if x < 2: continue
    la_so_nguyen_to = True
    i = 2
    while i <= math.sqrt(x):
        if x % i == 0: 
            la_so_nguyen_to = False
            break
        i += 1
    if la_so_nguyen_to:
        ds_so_nguyen_to.append(x)

if not ds_so_nguyen_to:
    print("Khong co so nguyen to")
else:
    TBC = sum(ds_so_nguyen_to) / len(ds_so_nguyen_to)
    print(f"Danh sach so nguyen to: {ds_so_nguyen_to}, TBC = {TBC:.2f}")

# 3)
for i in range(N - 1):
    if a[i] % 2 == 0:
        for j in range(i + 1, N):
            if a[j] % 2 == 0 and a[i] > a[j]:
                a[i], a[j] = a[j], a[i]
print(f"Danh sach sau khi sap xep chan tang dan: {a}")

