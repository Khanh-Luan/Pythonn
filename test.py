# ==============================================================================
# TONG HOP CACH DUNG TUPLE - SET - DICTIONARY (TRONG PHAM VI SLIDE)
# Ban co the chay truc tiep file nay de xem ket qua tung phan.
# ==============================================================================


# ==============================================================================
# PHAN 1: TUPLE (Co thu tu, KHONG the them/xoa/sua truc tiep)
# ==============================================================================
print("=== PHAN 1: TUPLE ===")

# 1. Khai bao tuple
t_rong = ()
t_mot_pt = (50,)          # Bat buoc co dau phay neu chi co 1 phan tu! (50) la int
sv = ("SV01", "An", 8.5)
t_tu_list = tuple([1, 2, 3, 2])
print("Khai bao:", t_rong, t_mot_pt, sv, t_tu_list)

# Mau nhap tuple tu ban phim bang map:
# t_so = tuple(map(int, input("Nhap cac so cach nhau dau cach: ").split()))
# t_chu = tuple(map(str.strip, input("Nhap cac gia tri cach nhau dau phay: ").split(",")))

# 2. Truy xuat index, slicing, len, in, count, index
nums = (10, 20, 30, 20, 40)
print("Phan tu dau:", nums[0], "| Phan tu cuoi:", nums[-1])
print("Cat tu vi tri 1 -> 3:", nums[1:4])
print("Do dai:", len(nums), "| 20 co trong nums?", 20 in nums)
print("So lan xuat hien cua 20:", nums.count(20))
print("Vi tri dau tien cua 20:", nums.index(20))  # Luu y: index() bao loi neu khong co

# 3. Toan tu + (noi tuple) va * (nhan ban tuple)
t_moi = (1, 2) + (3, 4)
t_lap = ("Hi!",) * 3
print("Noi tuple:", t_moi, "| Nhan ban:", t_lap)

# 4. Sua gia tri trong tuple gian tiep qua list
tam = list(sv)
tam[2] = 9.0
sv = tuple(tam)
print("Sau khi sua gian tiep:", sv)

# 5. Unpacking (mo goi) tuple
ma, ten, diem = sv
print("Unpacking:", ma, "-", ten, "-", diem)

dau, *con_lai = nums      # Dau * gom cac phan tu con lai thanh 1 list
print("Dau:", dau, "| Con lai:", con_lai)

# 6. List chua cac tuple & sap xep nhieu tieu chi (khong dung lambda)
ds_sp = [
    ("SP03", "But", 15000),
    ("SP01", "Vo", 20000),
    ("SP02", "Banh", 15000),
    ("SP04", "Cap", 120000)
]
# Sap xep: Gia giam dan -> neu bang gia thi Ten tang dan
for i in range(len(ds_sp) - 1):
    for j in range(i + 1, len(ds_sp)):
        sp1 = ds_sp[i]
        sp2 = ds_sp[j]
        # So sanh (-gia, ten) de gia giam dan va ten tang dan
        if (-sp1[2], sp1[1]) > (-sp2[2], sp2[1]):
            ds_sp[i], ds_sp[j] = ds_sp[j], ds_sp[i]
print("Danh sach SP sau sap xep:", ds_sp)


# ==============================================================================
# PHAN 2: SET (Khong thu tu, KHONG index, tu dong loai bo trung lap)
# ==============================================================================
print("\n=== PHAN 2: SET ===")

# 1. Khai bao set & loc trung tu list
s_rong = set()            # Luu y: {} la dict rong, KHONG phai set rong!
s_co_san = {"Apple", "Google", "Meta"}
ds_trung = [1, 2, 2, 3, 3, 3, 4]
s_loc_trung = set(ds_trung)
print("Set rong:", s_rong)
print("Loc trung tu list:", s_loc_trung)

# Mau nhap set tu ban phim bang map:
# lop_python = set(map(str.strip, input("Nhap ma SV lop Python: ").split()))

# 2. Them, xoa, kiem tra va duyet set
s_co_san.add("Amazon")                  # Them 1 phan tu
s_co_san.update(["IBM", "Oracle"])      # Them nhieu phan tu tu list/tuple/set
print("Sau khi add & update:", s_co_san)

s_co_san.discard("Tesla")               # Khong co 'Tesla' -> KHONG bao loi
s_co_san.remove("IBM")                  # Co 'IBM' -> xoa (neu khong co se bao KeyError)
pt_bi_xoa = s_co_san.pop()              # Xoa ngau nhien 1 phan tu
print("Da pop:", pt_bi_xoa, "| Set con lai:", s_co_san)
print("'Google' co trong set?", "Google" in s_co_san)

print("Duyet set:", end=" ")
for cty in s_co_san:
    print(cty, end=" | ")
print()

# 3. Cac phep toan tap hop giua A va B
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print("Hop (A | B):", A.union(B), "hoac", A | B)
print("Giao (A & B):", A.intersection(B), "hoac", A & B)
print("Hieu (A - B):", A.difference(B), "hoac", A - B)
print("Khac biet doi xung (A ^ B):", A.symmetric_difference(B), "hoac", A ^ B)
print("A la tap con cua B?", A.issubset(B))
print("A va B roi rac (khong chung)?", A.isdisjoint(B))


# ==============================================================================
# PHAN 3: DICTIONARY (Cap key: value, key duy nhat, truy cap qua key)
# ==============================================================================
print("\n=== PHAN 3: DICTIONARY ===")

# 1. Khai bao dictionary
d_rong = {}
diem_mon = {"Toan": 8.0, "Ly": 7.5, "Hoa": 9.0}
sv_dict = dict(ten="Nam", tuoi=19)
print("Khai bao dict:", d_rong, diem_mon, sv_dict)

# Mau tao dict tu 2 dong nhap bang map:
# keys = list(map(str.strip, input("Nhap danh sach key: ").split(",")))
# vals = list(map(int, input("Nhap danh sach gia tri: ").split(",")))
# d_nhap = {}
# for i in range(min(len(keys), len(vals))):
#     d_nhap[keys[i]] = vals[i]

# 2. Truy xuat va kiem tra key
print("Diem Toan:", diem_mon["Toan"])
print("Diem Ly (get):", diem_mon.get("Ly"))
print("Diem Anh (get mac dinh):", diem_mon.get("Anh", 0))   # Khong co key -> tra ve 0
if "Hoa" in diem_mon:
    print("Co mon Hoa trong dict, diem =", diem_mon["Hoa"])

# 3. Them moi, sua gia tri va CONG DON gia tri
diem_mon["Anh"] = 8.5       # Key chua co -> them moi
diem_mon["Ly"] = 8.0        # Key da co -> ghi de gia tri moi

# Mau cong don khi nhap them so luong/so tien:
chi_tieu = {"An": 200, "Di lai": 50, "Giai tri": 0, "Khac": 0}
mon_moi = "An"
tien_moi = 150
if mon_moi in chi_tieu:
    chi_tieu[mon_moi] += tien_moi
else:
    chi_tieu[mon_moi] = tien_moi
print("Chi tieu sau khi cong don:", chi_tieu)

# 4. copy(), update() va gop 2 dict co cong don
d1 = {"An": 100, "Sach": 50}
d2 = {"An": 40, "Nuoc": 30}

d_update = d1.copy()
d_update.update(d2)         # Luu y: update() se GHI DE key 'An' thanh 40!
print("Gop bang update() (ghi de):", d_update)

d_gop_cong_don = d1.copy()
for k, v in d2.items():
    if k in d_gop_cong_don:
        d_gop_cong_don[k] += v
    else:
        d_gop_cong_don[k] = v
print("Gop bang vong for (cong don):", d_gop_cong_don)

# 5. Duyet dict (.keys(), .values(), .items()) va tinh tong
tong_chi = 0
for v in chi_tieu.values():
    tong_chi += v
print("Cac key:", list(chi_tieu.keys()))
print("Tong chi tieu:", tong_chi)
for k, v in chi_tieu.items():
    print(" ", k, "->", v)

# 6. Xoa phan tu (.pop, .popitem) & xoa nhieu key theo dieu kien an toan
d_tam = {"a": 1, "b": 2, "c": 3}
d_tam.pop("b")              # Xoa theo key 'b'
d_tam.popitem()             # Xoa cap key:value cuoi cung ('c': 3)
print("Sau khi pop & popitem:", d_tam)

# Xoa toan bo cac muc co gia tri bang 0 (duyet tren list(d.keys()) de tranh loi!)
for k in list(chi_tieu.keys()):
    if chi_tieu[k] == 0:
        chi_tieu.pop(k)
print("Chi tieu sau khi xoa cac muc bang 0:", chi_tieu)

# 7. Loc dict theo dieu kien & sap xep list(d.items()) tim max/min
diem_cao = {}
for mon, d in diem_mon.items():
    if d >= 8.5:
        diem_cao[mon] = d
print("Cac mon diem >= 8.5:", diem_cao)

ds_items = list(diem_mon.items())
for i in range(len(ds_items) - 1):
    for j in range(i + 1, len(ds_items)):
        if ds_items[i][1] < ds_items[j][1]:     # Sap xep giam dan theo value (diem)
            ds_items[i], ds_items[j] = ds_items[j], ds_items[i]
print("Mon diem cao nhat:", ds_items[0], "| Mon diem thap nhat:", ds_items[-1])



# ==============================================================================
# PHAN 4: DICTIONARY LONG NHAU (NESTED DICTIONARY)
# ==============================================================================
print("\n=== PHAN 4: DICTIONARY LONG NHAU ===")

# 1. Khai bao dictionary long nhau (2 cach)
# Cach 1: Khai bao truc tiep
lop_hoc = {
    "SV01": {
        "ten": "An",
        "tuoi": 19,
        "diem": {"Toan": 8.0, "Python": 9.5}
    },
    "SV02": {
        "ten": "Binh",
        "tuoi": 20,
        "diem": {"Toan": 9.0, "Python": 8.5}
    }
}

# Cach 2: Tao dict con rieng roi gan vao dict cha
sv3 = {
    "ten": "Chi",
    "tuoi": 19,
    "diem": {"Toan": 7.5, "Python": 9.5}
}
lop_hoc["SV03"] = sv3

# 2. Truy xuat nhieu tang ([][] va .get() an toan)
print("Ten SV01:", lop_hoc["SV01"]["ten"])
print("Diem Python cua SV01:", lop_hoc["SV01"]["diem"]["Python"])

# Truy xuat an toan khi khong chac key cha hoac key con co ton tai khong:
print("Tra cuu SV99 an toan:", lop_hoc.get("SV99", {}).get("ten", "Khong co SV nay"))

# 3. Them moi, cap nhat va xoa trong dictionary long nhau
lop_hoc["SV01"]["tuoi"] = 20                     # Sua thong tin tang 2
lop_hoc["SV01"]["diem"]["Ly"] = 8.5              # Them mon moi vao dict tang 3
lop_hoc["SV02"].pop("tuoi")                      # Xoa 1 key ben trong SV02
print("Thong tin SV01 sau cap nhat:", lop_hoc["SV01"])
print("Thong tin SV02 sau khi xoa tuoi:", lop_hoc["SV02"])

# 4. Duyet dictionary long nhau & tinh toan tren dict con
print("Bang diem trung binh tung sinh vien:")
for ma_sv, thong_tin in lop_hoc.items():
    ten_sv = thong_tin["ten"]
    bang_diem = thong_tin["diem"]
    dtb = sum(bang_diem.values()) / len(bang_diem)
    print(f"  {ma_sv} - {ten_sv}: DTB = {dtb:.2f} | Chi tiet: {bang_diem}")

# 5. Mau gom nhom du lieu nhap nhieu dong bang dict long nhau (rat hay thi!)
# Vi du: Moi dong gom (ten_hs, diem), 1 hoc sinh xuat hien nhieu lan
du_lieu_mau = [("Binh", 7.0), ("An", 8.0), ("Binh", 9.0), ("An", 8.0), ("Dung", 4.5)]
bang_thong_ke = {}
# Mau nhap tu ban phim:
# n = int(input())
# for _ in range(n):
#     ten, diem = input().split()
#     diem = float(diem)
for ten, diem in du_lieu_mau:
    if ten not in bang_thong_ke:
        bang_thong_ke[ten] = {"tong_diem": diem, "so_bai": 1}
    else:
        bang_thong_ke[ten]["tong_diem"] += diem
        bang_thong_ke[ten]["so_bai"] += 1

print("Gom nhom bang dict long nhau:", bang_thong_ke)
for ten, info in bang_thong_ke.items():
    dtb = info["tong_diem"] / info["so_bai"]
    print(f"  {ten}: nop {info['so_bai']} bai -> DTB = {dtb:.2f}")

# 6. Sap xep dictionary long nhau bang lambda
# Vi du: Sap xep lop_hoc theo diem Python giam dan -> neu bang nhau thi ten tang dan
ds_xep_hang = sorted(
    lop_hoc.items(),
    key=lambda item: (-item[1]["diem"]["Python"], item[1]["ten"])
)
print("Xep hang theo diem Python giam dan:")
for ma_sv, thong_tin in ds_xep_hang:
    print(f"  {ma_sv} - {thong_tin['ten']}: Python = {thong_tin['diem']['Python']}")

# 7. Luu y bay copy() voi dictionary long nhau (Shallow Copy vs Deep Copy)
import copy
ban_sao_nong = lop_hoc.copy()             # Chi copy tang ngoai, dict con van chung vung nho!
ban_sao_sau = copy.deepcopy(lop_hoc)      # Tach hoan toan moi tang ben trong
ban_sao_sau["SV01"]["ten"] = "An (Ban sao)"
print("Ten goc SV01 van giu nguyen:", lop_hoc["SV01"]["ten"])
