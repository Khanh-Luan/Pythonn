# Gộp hai danh sách dictionary
def make_dict(keys, values):
    result = {}
    n = min(len(keys), len(values))
    for i in range(n):
        result[keys[i]] = values[i]
    return result



ket_qua = make_dict(["a", "b", "c"], [1, 2, 3])

print(ket_qua)   # -> {'a': 1, 'b': 2, 'c': 3}


sv = {"ten": "Nam", "diem": 8.5}

sv["tuoi"] = 20               # Thêm mới hoặc cập nhật nếu key đã có
print(sv.get("lop", "Chưa có"))  # Lấy giá trị an toàn, tránh lỗi KeyError
sv.pop("tuoi")                # Xóa theo key

# Duyệt dict
for k, v in sv.items():
    print(k, "->", v)