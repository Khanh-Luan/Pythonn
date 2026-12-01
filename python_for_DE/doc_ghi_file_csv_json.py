# ========= Đọc/ghi file (CSV, JSON) =========
# ==== BÀI 1 ====
import csv

file_path = "students.csv"

tong_diem = 0
so_luong_hoc_sinh = 0

print("--- Danh sách học sinh dưới dạng Dict ---")

# Mở file CSV để đọc
with open(file_path, mode="r", encoding="utf-8") as file:
    # Sử dụng csv.DictReader để đọc file dưới dạng dictionary
    csv_reader = csv.DictReader(file)

    for row in csv_reader:
        # In ra từng dòng dưới dạng dict
        print(dict(row))

        # Chuyển đổi điểm từ chuỗi sang số thực và cộng dồn
        diem = float(row["score"])
        tong_diem += diem
        so_luong_hoc_sinh += 1

print("----------------------------------------")

# Tính và in ra điểm trung bình
if so_luong_hoc_sinh > 0:
    diem_trung_binh = tong_diem / so_luong_hoc_sinh
    print(
        f"Điểm trung bình của {so_luong_hoc_sinh} học sinh là: {diem_trung_binh:.2f}"
    )
else:
    print("Không có dữ liệu học sinh để tính điểm trung bình.")

# ==== BÀI 2 ====
import csv

data = [
    {"name": "Duc", "age": 21, "score": 7},
    {"name": "Hoa", "age": 23, "score": 6},
]

cac_cot = ["name", "age", "score"]

file_output = "new_students.csv"

with open(file_output, mode="w", encoding="utf-8", newline="") as file: # newline="" để tránh dòng trống bên csv
    csv_writer = csv.DictWriter(file, fieldnames=cac_cot) # fieldnames: Tạo ra cái khung gồm 3 cột: Tên, Điểm, Kết Quả
    csv_writer.writeheader() # writeheader(): Đóng dấu tên 3 cột đó lên dòng đầu tiên

    for row in data:
        csv_writer.writerow(row) # writerow(row): Cứ mỗi vòng lặp, 
                                 # bốc dữ liệu của một học sinh xếp đúng vào 3 cột rồi ghi xuống file.
print(f"Đã ghi dữ liệu thành công ra file '{file_output}'!")

# ==== BÀI 3 ====
import json

info = {"name": "An", "age": 20, "subjects": ["Toán", "Lý", "Hóa"]}

file_output = "info.json"

with open(file_output, mode="w", encoding="utf-8") as file:
    json.dump(info, file, ensure_ascii=False, indent=4) #indent=4 để file json ko nằm trên 1 dòng
                          # ensure_ascii để viết tiếng việt có dấu
print("Đã ghi vào file json thành công!")

with open(file_output, mode="r", encoding="utf-8") as file:
    json_read = json.load(file)
print("--- Dữ liệu đọc lại từ file JSON ---")
print(json_read)