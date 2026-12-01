# ==============================================================================
# ĐỀ ÔN TẬP TỔNG HỢP SỐ 02 (20 ĐIỂM)
# Phạm vi: Nhập xuất (map), Rẽ nhánh, Vòng lặp, List, Tuple, Set, Dictionary
# (Chỉ dùng kiến thức trong slide - không cần dùng def, lambda, file)
# ==============================================================================


# ------------------------------------------------------------------------------
# Bài 1 (5.0 điểm): SỐ ĐẢO NGUYÊN TỐ
# Một số nguyên dương x được gọi là "số đặc biệt" nếu viết ngược các chữ số của x
# từ phải sang trái ta thu được một số nguyên tố (ví dụ: 13 viết ngược là 31 là
# số nguyên tố; 12 viết ngược là 21 không phải số nguyên tố).
# Yêu cầu: Cho hai số nguyên dương A và B (A <= B). Tính tổng tất cả các số đặc
# biệt nằm trong đoạn [A, B]. Nếu không có số nào thì in ra -1.
#
# Dữ liệu vào: Một dòng chứa 2 số nguyên dương A, B cách nhau bởi dấu cách.
# Kết quả:     Một số nguyên duy nhất là tổng tìm được (hoặc -1).
#
# Ví dụ:
# +-----------+---------+------------------------------------------------------+
# | Nhập vào  | Kết quả | Giải thích                                           |
# +-----------+---------+------------------------------------------------------+
# | 10 15     | 38      | Từ 10 -> 15 có số đảo lần lượt: 1, 11, 21, 31, 41, 51|
# |           |         | Các số đảo nguyên tố là 11, 31, 41 ứng với x là      |
# |           |         | 11, 13, 14 => Tổng = 11 + 13 + 14 = 38.              |
# +-----------+---------+------------------------------------------------------+
# | 24 28     | -1      | Không có số nào có số đảo là số nguyên tố.           |
# +-----------+---------+------------------------------------------------------+
# ------------------------------------------------------------------------------
# BÀI LÀM BÀI 1:
import math
def so_nguyen_to(x):
    if x < 2:
        return False
    for i in range(2, math.isqrt(x) + 1):
        if x % i == 0:
            return False
    return True

def dao_so(x):
    tam = 0 
    while x > 0:
        tam = tam * 10 + (x % 10)
        x //= 10
    return tam

A, B = map(int, input().split())
tong_so_dac_biet = 0
for i in range(A,B+1):
    so_bi_dao = dao_so(i)
    if so_nguyen_to(so_bi_dao):
        tong_so_dac_biet += i
if tong_so_dac_biet == 0:
    print(-1)
else:
    print(tong_so_dac_biet)
# ------------------------------------------------------------------------------
# Bài 2 (5.0 điểm): BỘI SỐ PHÂN BIỆT
# Cho dãy gồm N số nguyên và một số nguyên dương K. Hãy lọc ra các số chia hết
# cho K trong dãy (mỗi giá trị chỉ lấy 1 lần duy nhất, không trùng lặp), sau đó
# sắp xếp và in ra theo thứ tự giảm dần.
#
# Dữ liệu vào:
#   - Dòng 1: Hai số nguyên dương N và K cách nhau bởi dấu cách.
#   - Dòng 2: N số nguyên cách nhau bởi dấu cách.
# Kết quả: Các số thỏa mãn in giảm dần cách nhau bởi dấu cách (nếu không có in -1).
#
# Ví dụ:
# +--------------------+---------+---------------------------------------------+
# | Nhập vào           | Kết quả | Giải thích                                  |
# +--------------------+---------+---------------------------------------------+
# | 7 3                | 15 9 6  | Các số chia hết cho 3 (bỏ trùng) là 9, 15, 6|
# | 9 4 15 9 6 10 15   |         | Sắp xếp giảm dần được: 15 9 6.              |
# +--------------------+---------+---------------------------------------------+
# | 4 5                | -1      | Không có số nào trong dãy chia hết cho 5.   |
# | 2 7 8 11           |         |                                             |
# +--------------------+---------+---------------------------------------------+
# ------------------------------------------------------------------------------
# BÀI LÀM BÀI 2:
N, K = map(int, input().split())
ds = list(map(int, input().split()))

ds_bo_trung = []
for x in ds:
    if x % K == 0 and x not in ds_bo_trung:
        ds_bo_trung.append(x)
if len(ds_bo_trung) == 0:
    print(-1)
else:
    ds_bo_trung.sort(reverse=True)
    print(*ds_bo_trung)
# ------------------------------------------------------------------------------
# Bài 3 (5.0 điểm): GIAO LƯU CÂU LẠC BỘ (Set & Tuple)
# Nhà trường thống kê danh sách mã học sinh tham gia CLB Tin học và CLB Tiếng Anh.
# Hãy tìm danh sách học sinh tham gia cả hai CLB, đồng thời đóng gói thống kê
# số lượng vào một tuple.
#
# Dữ liệu vào:
#   - Dòng 1: Các mã học sinh của CLB Tin học (cách nhau bởi dấu cách).
#   - Dòng 2: Các mã học sinh của CLB Tiếng Anh (cách nhau bởi dấu cách).
# Kết quả:
#   - Dòng 1: Các mã học sinh tham gia CẢ HAI CLB theo thứ tự tăng dần, cách nhau
#             bởi dấu cách (nếu không có học sinh chung nào thì in -1).
#   - Dòng 2: Một tuple dạng (tong_so_hs, so_hs_chi_1_clb), trong đó tong_so_hs là
#             tổng số học sinh phân biệt của cả 2 CLB, so_hs_chi_1_clb là số học
#             sinh chỉ tham gia đúng 1 trong 2 CLB.
#
# Ví dụ:
# +-------------------------+-----------+--------------------------------------+
# | Nhập vào                | Kết quả   | Giải thích                           |
# +-------------------------+-----------+--------------------------------------+
# | HS03 HS01 HS02 HS01     | HS02 HS03 | Chung 2 CLB: HS02, HS03.             |
# | HS02 HS04 HS03 HS05     | (5, 3)    | Tổng 5 HS phân biệt (HS01 -> HS05);  |
# |                         |           | Chỉ học 1 CLB gồm 3 HS: 01, 04, 05.  |
# +-------------------------+-----------+--------------------------------------+
# | HS01 HS02               | -1        | Không có HS chung; tổng 4 HS, cả 4   |
# | HS03 HS04               | (4, 4)    | đều chỉ học đúng 1 CLB.              |
# +-------------------------+-----------+--------------------------------------+
# ------------------------------------------------------------------------------
# BÀI LÀM BÀI 3:
                                
hs_thamgia_CLB_Tinhoc = set(input().split())
hs_thamgia_CLB_Tienganh = set(input().split())

chung = sorted(hs_thamgia_CLB_Tienganh & hs_thamgia_CLB_Tinhoc)
if len(chung) == 0:
    print(-1)
else:
    print(*chung)
tong_so_hs = len(hs_thamgia_CLB_Tinhoc | hs_thamgia_CLB_Tienganh)
so_hs_chi_1_clb = len(hs_thamgia_CLB_Tinhoc ^ hs_thamgia_CLB_Tienganh)
thong_ke = (tong_so_hs, so_hs_chi_1_clb)
print(thong_ke)

# ------------------------------------------------------------------------------
# Bài 4 (5.0 điểm): MẶT HÀNG BÁN CHẠY (Dictionary)
# Cửa hàng ghi nhận N đơn hàng trong ngày, mỗi đơn gồm tên mặt hàng và số lượng
# bán ra. Hãy dùng dictionary để cộng dồn tổng số lượng bán của từng mặt hàng,
# sau đó tìm mặt hàng bán được nhiều nhất (nếu có nhiều mặt hàng cùng đạt số lượng
# lớn nhất thì chọn mặt hàng có tên đứng trước theo thứ tự bảng chữ cái).
#
# Dữ liệu vào:
#   - Dòng 1: Số nguyên dương N là số lượng đơn hàng.
#   - N dòng tiếp theo: Mỗi dòng gồm tên mặt hàng (viết liền) và số nguyên dương
#     là số lượng bán, cách nhau bởi dấu cách.
# Kết quả: Một dòng ghi <ten_mat_hang> và <tong_so_luong> cách nhau bởi dấu cách.
#
# Ví dụ:
# +----------+---------+-------------------------------------------------------+
# | Nhập vào | Kết quả | Giải thích                                            |
# +----------+---------+-------------------------------------------------------+
# | 5        | Keo 18  | Tổng từng loại: {'Sua': 18, 'Banh': 17, 'Keo': 18}.   |
# | Sua 10   |         | Sua và Keo cùng cao nhất (18), nhưng 'Keo' đứng trước |
# | Banh 15  |         | 'Sua' theo bảng chữ cái nên kết quả là Keo 18.        |
# | Sua 8    |         |                                                       |
# | Keo 18   |         |                                                       |
# | Banh 2   |         |                                                       |
# +----------+---------+-------------------------------------------------------+
# ------------------------------------------------------------------------------
# BÀI LÀM BÀI 4:
N = int(input())
thong_ke = {}

for i in range(N):
    ten, sl = input().split()
    sl = int(sl)    
    if ten in thong_ke:
        thong_ke[ten] += sl
    else:
        thong_ke[ten] = sl  
max_ten = ""
max_sl = -1
for ten, sl in thong_ke.items():
    if sl > max_sl:
        max_sl = sl
        max_ten = ten
    elif sl == max_sl and ten < max_ten:
        max_ten = ten
print(max_ten, max_sl)

