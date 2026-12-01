# Tìm phần tử xuất hiện nhiều nhất trong danh sách
def most_frequent(lst):
    if len(lst) == 0:              # xử lý trường hợp danh sách rỗng
        return None

    count = {}                      # dictionary đếm số lần xuất hiện
    for item in lst:
        if item in count:
            count[item] += 1
        else:
            count[item] = 1

    best_item = lst[0]              # giả sử phần tử đầu tiên là "ứng viên" tốt nhất
    best_count = count[lst[0]]

    for item in lst:
        if count[item] > best_count:    # tìm thấy phần tử có số đếm lớn hơn
            best_item = item
            best_count = count[item]

    return best_item


# Test thử
print(most_frequent([1, 3, 2, 3, 4, 3, 2]))   # 3
print(most_frequent(["a", "b", "a", "b"]))    # a
print(most_frequent([5]))                     # 5
print(most_frequent([]))                      # None