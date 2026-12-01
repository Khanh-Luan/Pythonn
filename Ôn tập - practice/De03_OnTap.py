# ==============================================================================
# ĐỀ ÔN TẬP TỔNG HỢP SỐ 03 (20 ĐIỂM)
# Phạm vi: Vòng lặp, List, Tuple, Set, Dictionary + Hàm (def, lambda, map)
# ==============================================================================


# ------------------------------------------------------------------------------
# Bài 1 (5.0 điểm): SỐ SIÊU NGUYÊN TỐ CHẴN (def + List / lambda)
# Một số nguyên dương x được gọi là "số siêu nguyên tố chẵn" nếu bản thân x là
# số nguyên tố VÀ tổng các chữ số của x là một số chẵn (ví dụ: 11 là số nguyên tố
# và 1 + 1 = 2 chẵn nên thỏa mãn; 23 là số nguyên tố nhưng 2 + 3 = 5 lẻ nên loại).
# Yêu cầu: Cho dãy gồm N số nguyên, hãy lọc và in ra các số siêu nguyên tố chẵn
# theo đúng thứ tự xuất hiện ban đầu. Nếu không có số nào thì in -1.
# (Gợi ý: Viết hàm kiểm tra nguyên tố, hàm tính tổng chữ số rồi duyệt/lọc danh sách)
#
# Dữ liệu vào:
#   - Dòng 1: Số nguyên dương N.
#   - Dòng 2: N số nguyên cách nhau bởi dấu cách.
# Kết quả: Các số thỏa mãn cách nhau bởi dấu cách (hoặc -1 nếu không có).
#
# Ví dụ:
# +-------------------+---------+----------------------------------------------+
# | Nhập vào          | Kết quả | Giải thích                                   |
# +-------------------+---------+----------------------------------------------+
# | 7                 | 11 2 13 | Các số nguyên tố trong dãy là: 7, 11, 2, 23, |
# | 7 11 15 2 23 13 9 |         | 13. Trong đó 11 (tổng 2), 2 (tổng 2), 13     |
# |                   |         | (tổng 4) có tổng chữ số chẵn => 11 2 13.     |
# +-------------------+---------+----------------------------------------------+
# | 4                 | -1      | Các số nguyên tố đều có tổng chữ số lẻ.      |
# | 3 5 7 23          |         |                                              |
# +-------------------+---------+----------------------------------------------+
# ------------------------------------------------------------------------------
# BÀI LÀM BÀI 1:
def kiem_tra_so_nguyen_to(x):
    if x < 2:
        return False
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            return False
    return True

def tong_chu_so(x):
    tam = 0
    while x > 0:
        tam += x % 10
        x //= 10
    return tam

n = int(input())
arr = list(map(int, input().split()))

def loc_mang(f, ds):
    kq = []
    for x in ds:
        if f(x):
            kq.append(x)
    return kq

ket_qua = loc_mang(lambda x: kiem_tra_so_nguyen_to(x) and tong_chu_so(x) % 2 == 0, arr)

if len(ket_qua) > 0:
    print(*ket_qua)
else:
    print(-1)



# ------------------------------------------------------------------------------
# Bài 2 (5.0 điểm): SẮP XẾP TỌA ĐỘ ĐIỂM (Tuple + List + lambda sort)
# Trên mặt phẳng Oxy, cho N điểm nguyên (x, y). Bình phương khoảng cách từ điểm
# (x, y) đến gốc tọa độ (0, 0) là d^2 = x^2 + y^2.
# Hãy lưu N điểm vào một list các tuple (x, y) và sắp xếp theo thứ tự ưu tiên:
#   1. Khoảng cách đến gốc tọa độ tăng dần (so sánh theo x^2 + y^2).
#   2. Nếu bằng nhau thì hoành độ x tăng dần.
#   3. Nếu vẫn bằng nhau thì tung độ y tăng dần.
#
# Dữ liệu vào:
#   - Dòng 1: Số nguyên dương N.
#   - N dòng tiếp theo: Mỗi dòng gồm 2 số nguyên x, y cách nhau bởi dấu cách.
# Kết quả: In ra list chứa các tuple (x, y) sau khi sắp xếp.
#
# Ví dụ:
# +----------+-----------------------------------+-----------------------------+
# | Nhập vào | Kết quả                           | Giải thích                  |
# +----------+-----------------------------------+-----------------------------+
# | 4        | [(-1, 1), (1, -1), (0, 2), (3, 4)]| d^2 lần lượt:               |
# | 3 4      |                                   | (3,4)->25, (1,-1)->2,       |
# | 1 -1     |                                   | (-1,1)->2, (0,2)->4.        |
# | -1 1     |                                   | Giữa (-1,1) và (1,-1) cùng  |
# | 0 2      |                                   | d^2 = 2, -1 < 1 nên (-1,1)  |
# |          |                                   | đứng trước.                 |
# +----------+-----------------------------------+-----------------------------+
# ------------------------------------------------------------------------------
# BÀI LÀM BÀI 2:
N = int(input())
ds = []
for i in range(N):
    x, y = map(int, input().split())
    ds.append((x, y))

ds.sort(key=lambda p: (p[0]**2 + p[1]**2, p[0], p[1]))
print(ds)





# ------------------------------------------------------------------------------
# Bài 3 (5.0 điểm): TỪ CHUNG VÀ TỪ RIÊNG (Set + List)
# Cho hai câu văn chỉ gồm các chữ cái và khoảng trắng. Không phân biệt chữ hoa
# hay chữ thường (chuyển hết về chữ thường bằng .lower()), hãy thực hiện:
#   1. Tìm các từ xuất hiện ở CẢ HAI câu và có độ dài từ 3 ký tự trở lên, in ra
#      theo thứ tự bảng chữ cái tăng dần (nếu không có từ nào thì in -1).
#   2. Đếm số lượng từ phân biệt CHỈ xuất hiện ở câu 1 mà không có ở câu 2.
#
# Dữ liệu vào:
#   - Dòng 1: Chuỗi câu văn thứ nhất.
#   - Dòng 2: Chuỗi câu văn thứ hai.
# Kết quả:
#   - Dòng 1: Các từ chung có độ dài >= 3 (tăng dần, cách nhau dấu cách) hoặc -1.
#   - Dòng 2: Số lượng từ chỉ có ở câu 1 mà không có ở câu 2.
#
# Ví dụ:
# +----------------------------------+------------+----------------------------+
# | Nhập vào                         | Kết quả    | Giải thích                 |
# +----------------------------------+------------+----------------------------+
# | Toi hoc Python va hoc Toan       | hoc python | Chung: {'hoc','python','va'|
# | An hoc python o truong va o nha  | 2          | }, lọc len >= 3 còn 'hoc', |
# |                                  |            | 'python'. Chỉ có ở câu 1:  |
# |                                  |            | {'toi', 'toan'} => 2 từ.   |
# +----------------------------------+------------+----------------------------+
# | ai di do                         | -1         | Từ chung 'di' dài 2 (< 3)  |
# | di la den                        | 2          | => -1. Riêng câu 1: 2 từ.  |
# +----------------------------------+------------+----------------------------+
# ------------------------------------------------------------------------------
# BÀI LÀM BÀI 3:
chuoi_thu_nhat = set(map(str.strip, input().lower().split()))
chuoi_thu_hai = set(map(str.strip, input().lower().split()))
tu_chung = []
for tu in chuoi_thu_nhat & chuoi_thu_hai:
    if len(tu) >= 3:
        tu_chung.append(tu)

tu_chung.sort()

if len(tu_chung) > 0:
    print(*tu_chung)
else:
    print(-1)
print(len(chuoi_thu_nhat - chuoi_thu_hai))





# ------------------------------------------------------------------------------
# Bài 4 (5.0 điểm): XẾP HẠNG ĐIỂM TRUNG BÌNH (Dictionary + lambda sort)
# Lớp học có N lượt chấm bài. Mỗi lượt gồm tên học sinh (viết liền) và điểm số
# (số thực). Một học sinh có thể nộp nhiều bài nên xuất hiện nhiều lần.
# Yêu cầu: Tính điểm trung bình (ĐTB) của từng học sinh, lọc ra những học sinh
# đạt (ĐTB >= 5.0) và in theo thứ tự ĐTB giảm dần (nếu cùng ĐTB thì tên tăng dần
# theo bảng chữ cái A-Z). Nếu không có học sinh nào đạt thì in -1.
#
# Dữ liệu vào:
#   - Dòng 1: Số nguyên dương N.
#   - N dòng tiếp theo: Mỗi dòng gồm <Ten> và <Diem> cách nhau bởi dấu cách.
# Kết quả: Mỗi học sinh đạt in trên 1 dòng theo mẫu: <Ten> <DTB làm tròn 2 chữ số>
#          (hoặc một dòng duy nhất ghi -1 nếu không ai đạt).
#
# Ví dụ:
# +----------+-----------+-----------------------------------------------------+
# | Nhập vào | Kết quả   | Giải thích                                          |
# +----------+-----------+-----------------------------------------------------+
# | 6        | An 8.00   | Binh: (7+9)/2 = 8.00; An: (8+8)/2 = 8.00;           |
# | Binh 7   | Binh 8.00 | Dung: (4+5)/2 = 4.50 (< 5.0 nên loại).              |
# | An 8     |           | An và Binh cùng 8.00, 'An' < 'Binh' nên An trước.   |
# | Dung 4   |           |                                                     |
# | Binh 9   |           |                                                     |
# | An 8     |           |                                                     |
# | Dung 5   |           |                                                     |
# +----------+-----------+-----------------------------------------------------+
# | 2        | -1        | Nam có ĐTB = 3.75 < 5.0 nên không đạt => in -1.     |
# | Nam 3.5  |           |                                                     |
# | Nam 4.0  |           |                                                     |
# +----------+-----------+-----------------------------------------------------+
# ------------------------------------------------------------------------------
# BÀI LÀM BÀI 4:

