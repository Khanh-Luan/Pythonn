while True:
    n = int(input())
    if n > 0:
        break
a = []
for i in range(n):
    so_thuc = float(input())
    if so_thuc % 3 ==0:
        a.append(so_thuc)
tong = sum(a)
print(tong)
