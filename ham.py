# def giai_pt_bac2(a, b, c):
#     if a == 0:
#         if b == 0:
#             return 'vo so nghiem' if c == 0 else 'vo nghiem'
#         return -c / b
#     else:
#         delta = b**2 - 4*a*c
#         if delta < 0:
#             return 'vo nghiem'
#         elif delta == 0:
#             return -b / (2*a)
#         else:
#             x1 = (-b + delta**0.5) / (2*a)
#             x2 = (-b - delta**0.5) / (2*a)
#             return x1, x2

# print(giai_pt_bac2(1, 3, -4))

def giai_thua(a):
    if a == 0:
        return 1
    return a*giai_thua(a-1)
result = giai_thua(3)
print(result)
# --------------------------------------------------------------
# Cách viết bằng def (2 dòng):
def tinh(a, b):
    return a ** 2 + b

# Cách viết bằng lambda (1 dòng - Câu 6 trắc nghiệm trong slide):
tinh = lambda a, b: a ** 2 + b

print(tinh(3, 4))  # Kết quả: 13

# -------------------------------------------------------------
ds = [('SV03', 'Minh', 8.5), ('SV01', 'An', 9.0), ('SV02', 'Binh', 9.0)]

# Sắp xếp: Điểm giảm dần (-x[2]) -> Tên tăng dần (x[1]) -> Mã SV tăng dần (x[0])
ds.sort(key=lambda x: (-x[2], x[1], x[0]))
print(ds)
# [('SV01', 'An', 9.0), ('SV02', 'Binh', 9.0), ('SV03', 'Minh', 8.5)]

# --------------------------------------------------------------
nums = [4, -3, 15, 0, 8, -9, 12]

# 1. Lọc các số dương
so_duong = list(filter(lambda x: x > 0, nums))
print(so_duong)   # [4, 15, 8, 12]

# 2. Lọc các số vừa chẵn vừa chia hết cho 3
chan_chia_3 = list(filter(lambda x: x % 2 == 0 and x % 3 == 0, nums))
print(chan_chia_3)  # [0, 12]

# -------------------------------------------------------------
import math

def la_snt(x):
    if x < 2:
        return False
    for i in range(2, math.isqrt(x) + 1):
        if x % i == 0:
            return False
    return True

a = [8, 3, 4, 7, 2, 9, 6]
ds_snt = list(filter(la_snt, a))
print(ds_snt)  # [3, 7, 2]

# ------------------------------------------------------------
diem_thi = {"An": 9.0, "Binh": 4.5, "Chi": 8.0, "Dung": 3.5}

# Lọc ra danh sách sinh viên đậu (điểm >= 5.0)
sv_dau = dict(filter(lambda item: item[1] >= 5.0, diem_thi.items()))
print(sv_dau)  # {'An': 9.0, 'Chi': 8.0}