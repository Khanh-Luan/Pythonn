n = int(input())
a = []
for i in range(n):
    x = float(input())
    a.append(x)

k = int(input())
dem = 0
for i in range(n):
    if a[i] < 0:
        dem += 1
        if dem == k:
            print(i)
            break
else:
    print("ko co phan tu am thu k")
