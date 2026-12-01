# Tính tổng 3 chữ số
x = int(input("Nhập số có ba chữ số: "))
a = x % 10            # lấy chữ số hàng đơn vị
num = x // 10         # sau khi chia 10, lấy được hai chữ số đầu
b = num % 10          # lấy chữ số hàng chục
c = num // 10         # lấy chữ số hàng trăm
print (f"Chữ số hàng đơn vị: {a}")
print (num)
print (f"Chữ số hàng chục: {b}")
print (f"Chữ số hàng trăm: {c}")
print (f"Tổng 3 chữ số: {a + b + c}")