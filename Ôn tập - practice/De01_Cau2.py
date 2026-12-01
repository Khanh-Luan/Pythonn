# ==============================================================================
# DE THI THU MON: NHAP MON LAP TRINH PYTHON (IPPA233277)
# Pham vi: Chuong 1 -> het Chuong 3 (List, Tuple, Set, Dictionary)
# Quy dinh: Chi dung kien thuc trong slide (chua dung def, lambda, file, OOP)
#           Khuyen khich dung map khi nhap day du lieu.
# ==============================================================================
#
# CAU 2 (3.5 diem) - Set & Tuple:
#
# Phan A (1.5 diem) - Thao tac voi Set:
#   Viet chuong trinh cho nguoi dung nhap 2 dong chua danh sach ma sinh vien
#   (cach nhau boi dau cach) dang ky hoc phan Python (luu vao tap hop lop_python)
#   va hoc phan CSDL (luu vao tap hop lop_csdl). Tim va in ra man hinh:
#   1. Tong so sinh vien phan biet dang ky it nhat mot trong hai lop va in ra tap hop do.
#   2. Tap hop sinh vien dang ky ca hai lop.
#   3. Tap hop sinh vien chi dang ky dung mot lop (khac biet doi xung giua hai lop).
#   4. Kiem tra xem lop_python co phai la tap hop con cua lop_csdl hay khong (True / False).
#
# Phan B (2.0 diem) - Thao tac voi Tuple va List:
#   Cho nguoi dung nhap nhieu dong thong tin sinh vien theo dinh dang MaSV,HoTen,Diem
#   (nhan Enter trong de ket thuc viec nhap). Moi sinh vien hop le duoc luu thanh
#   mot tuple dang (MaSV, HoTen, Diem) voi Diem la so thuc nam trong doan [0..10]
#   (neu diem nhap vao nam ngoai [0..10] thi in thong bao khong hop le va bo qua dong do).
#   Thuc hien:
#   1. Sap xep danh sach cac tuple theo thu tu uu tien:
#      Diem giam dan -> neu cung diem thi HoTen tang dan (theo bang chu cai A-Z)
#      -> neu cung ca ten thi MaSV tang dan.
#   2. In ra danh sach cac tuple sau khi sap xep.
#   3. Su dung ky thuat unpacking tuple de lay thong tin sinh vien dung dau bang
#      va in ra theo mau: Thu khoa: <MaSV> - <HoTen> - <Diem>
#
# Vi du minh hoa:
# - Test Phan A:
#   Input:
#     lop_python: SV01 SV02 SV03 SV02
#     lop_csdl: SV02 SV03 SV04 SV05
#   Output:
#     Tong so SV phan biet: 5 -> {'SV01', 'SV02', 'SV03', 'SV04', 'SV05'}
#     SV dang ky ca hai lop: {'SV02', 'SV03'}
#     SV chi dang ky dung 1 lop: {'SV01', 'SV04', 'SV05'}
#     lop_python la tap con cua lop_csdl: False
#
# - Test Phan B:
#   Input:
# SV03,Minh,8.5
# SV01,An,9.0
# SV04,An,8.5
# SV02,Binh,9.0
# SV05,An,8.5
#     (Enter trong)
#   Output:
#     [('SV01', 'An', 9.0), ('SV02', 'Binh', 9.0), ('SV04', 'An', 8.5), ('SV05', 'An', 8.5), ('SV03', 'Minh', 8.5)]
#     Thu khoa: SV01 - An - 9.0
# ==============================================================================
#                    BÀI LÀM 

# Phần A:
lop_python = set(map(str.strip, input().split()))
lop_csdl = set(map(str.strip, input().split()))
print(f"Tong so sinh vien dang ky it nhat mot trong hai mon: {len(lop_python | lop_csdl)}, tap hop: {lop_python | lop_csdl}")
print(f"Tap hop sinh vien dang ky ca hai lop: {lop_python & lop_csdl}")
print(f"Tap hop sinh vien dang ky mot lop: {lop_python ^ lop_csdl}")
print(f"lop_python la tap hop con cua lop_csdl: {lop_python.issubset(lop_csdl)}")

# Phần B:
ds = []
while True:
    s = input().strip()
    if s == "":
        break
    MaSV, HoTen, Diem = map(str.strip,s.split(","))
    Diem = float(Diem)
    if Diem < 0 or Diem > 10:
        print("Diem khong hop le")
        continue
    else:
        tp = (MaSV, HoTen, Diem)
        ds.append(tp)

for i in range(len(ds) - 1):
    for j in range(i + 1, len(ds)):
        t1 = (-ds[i][2], ds[i][1], ds[i][0])
        t2 = (-ds[j][2], ds[j][1], ds[j][0])
        if t1 > t2:
            ds[i], ds[j] = ds[j], ds[i]
print(ds)
if len(ds) > 0:
    ma, ten, diem = ds[0]
    print(f"Thu khoa: {ma} - {ten} - {diem}")