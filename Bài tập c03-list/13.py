lst = list(map(int, input("Nhap phan tu mang: ").split()))
k = int(input("Nhap gia tri k: "))
uoc_so_k = [x for x in lst if x != 0 and k % x == 0]
boi_so_k = [x for x in lst if (k != 0 and x % k == 0) or (k == 0 and x == 0)]
print("Nhung uoc so cua k: ")
for x in uoc_so_k:
    print(x, end = " ")
print("\nNhung boi so cua k: ")
for x in boi_so_k:
    print(x, end= " ")