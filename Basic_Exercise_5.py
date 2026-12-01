# Đếm số lần xuất hiện của ký tự
def char_count(s):
    s = s.lower().replace(" ", "")   # chuyển về chữ thường, bỏ dấu cách
    result = {}                       # dictionary rỗng để lưu kết quả

    for char in s:                    # duyệt qua từng ký tự trong chuỗi
        if char in result:            # nếu ký tự đã có trong dict
            result[char] += 1         # tăng số đếm lên 1
        else:                         # nếu chưa có
            result[char] = 1          # thêm mới với giá trị đếm là 1

    return result


# Test thử
for s in ["hello", "AaBb", "", "a a"]:
    print(s, "->", char_count(s))