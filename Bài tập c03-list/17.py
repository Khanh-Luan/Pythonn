def find_min_max_two_pointers(arr):
    if not arr:
        return None, None
    left = 0
    right = len(arr) - 1

    min_val = arr[0]
    max_val = arr[0]

    while left <= right:
        if arr[left] < arr[right]:
            if arr[left] < min_val:
                min_val = arr[left]
            if arr[right] > max_val:
                max_val = arr[right]
        else:
            if arr[right] < min_val:
                min_val = arr[right]
            if arr[left] > max_val:
                max_val = arr[left]
        left += 1
        right -= 1
    return min_val, max_val

lst = list(map(int, input("Nhap cac phan tu mang: ").split()))
min_val, max_val = find_min_max_two_pointers(lst)
print("Gia tri min: ", min_val)
print("Gia tri max: ", max_val)