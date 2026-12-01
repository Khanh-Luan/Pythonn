# ==============================================================================
# DE THI THU MON: NHAP MON LAP TRINH PYTHON (IPPA233277)
# Pham vi: Chuong 1 -> het Chuong 3 (List, Tuple, Set, Dictionary)
# Quy dinh: Chi dung kien thuc trong slide (chua dung def, lambda, file, OOP)
#           Khuyen khich dung map khi nhap day du lieu.
# ==============================================================================
#
# CAU 3 (3.5 diem) - Dictionary & Bai toan tong hop:
#
# Viet chuong trinh Quan ly chi tieu trong tuan su dung dictionary co ten chi_tieu,
# trong do key la ten danh muc va value la so tien da chi (don vi: nghin dong),
# duoc khoi tao san nhu sau:
#   chi_tieu = {"An uong": 0, "Di lai": 0, "Hoc tap": 0, "Giai tri": 0, "Khac": 0}
#
# Chuong trinh hien thi menu chay lap lai lien tuc cho den khi nguoi dung chon 0
# de thoat, gom cac chuc nang:
#
# 1. (1.0 diem) Nhap them khoan chi:
#    - Hoi nguoi dung nhap ten danh muc va so tien chi (> 0; neu <= 0 thi yeu cau nhap lai).
#    - Neu danh muc da co trong chi_tieu thi cong don so tien moi vao so tien hien co;
#      neu chua co thi them danh muc moi vao chi_tieu.
#
# 2. (0.75 diem) Thong ke chi tieu:
#    - Tinh tong so tien da chi trong tuan.
#    - Neu tong tien bang 0, in thong bao chua co khoan chi nao (tranh loi chia cho 0).
#    - Nguoc lai, in tong tien va chi tiet tung danh muc kem ty le phan tram chiem
#      trong tong chi (lam tron 1 chu so thap phan).
#
# 3. (1.0 diem) Xep hang & loc vuot ngan sach:
#    - Tim va in ra 2 danh muc chi nhieu nhat va 2 danh muc chi it nhat
#      (goi y: chuyen .items() sang list roi tu sap xep bang vong lap for).
#    - Cho nguoi dung nhap muc ngan sach M (nghin dong), tao va in ra mot dictionary
#      moi chi chua cac danh muc co so tien chi lon hon M.
#
# 4. (0.75 diem) Gop khoan chi phat sinh & Don dep dictionary:
#    - Cho nguoi dung nhap 2 dong bang map:
#      + Dong 1: danh sach ten cac danh muc phat sinh (cach nhau boi dau phay).
#      + Dong 2: danh sach so tien tuong ung cua cac danh muc do (cach nhau boi dau phay).
#    - Gop cac cap du lieu nay vao chi_tieu: neu trung danh muc thi cong don so tien,
#      neu la danh muc moi thi them vao.
#    - Xoa toan bo cac danh muc co so tien bang 0 khoi chi_tieu (su dung .pop())
#      va in lai chi_tieu sau khi cap nhat.
#
# Vi du luong chay mau:
# - O chuc nang 1, lan luot nhap: An uong: 500, Hoc tap: 300, Di lai: 200
# - Chon chuc nang 2:
#     Tong chi: 1000 nghin dong
#     An uong: 500 (50.0%), Di lai: 200 (20.0%), Hoc tap: 300 (30.0%),
#     Giai tri: 0 (0.0%), Khac: 0 (0.0%)
# - Chon chuc nang 3:
#     2 danh muc chi nhieu nhat: An uong (500), Hoc tap (300)
#     2 danh muc chi it nhat: Giai tri (0), Khac (0)
#     Nhap M = 250 -> Danh muc vuot ngan sach: {'An uong': 500, 'Hoc tap': 300}
# - Chon chuc nang 4:
#     Dong 1: An uong, Mua sam
#     Dong 2: 150, 250
#     Sau khi cong don va xoa cac muc bang 0:
#     {'An uong': 650, 'Di lai': 200, 'Hoc tap': 300, 'Mua sam': 250}
# ==============================================================================

