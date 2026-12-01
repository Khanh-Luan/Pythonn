# Tách từng chữ số của một số theo thứ tự ngược lại
n = input("Enter the number: ")
y = n[::-1]        # Ví dụ: 1234 -> 4321
k = "-".join(y)    # "ký tự ngăn cách".join()
print(k)
#--------------------------------------------------
# Bổ sung:

# y = n[::] --> Lấy toàn bộ phần tử
# y = n[::2] --> ABCDE thì chỉ lấy ACE
# y = n[::-1] --> Lấy từ cuối lên đầu
# Tóm lại y = n[start : stop : step]

# " ".join(y) là ghép từng phần tử trong y bằng dấu cách
