n = int(input())
a = []
k = int(input())

for i in range(n):
    x = int(input())
    a.append(x)

if k in a:
    print("Co ton tai k =", k)
    a = [x for x in a if x != k]
else:
    print("Khong ton tai k =", k)
print(a)
