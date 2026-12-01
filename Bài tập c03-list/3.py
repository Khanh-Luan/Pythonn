n = int(input())
a = []
for i in range(n):
    x = float(input())
    a.append(x)
for i in range(n):
    if a[i] < 0:
        print(i)
        break
else:
    print("Mang ko co so am")
