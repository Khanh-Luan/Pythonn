ds = []
print("Nhap thong tin dang 'name,age,score' (nhan Enter trong de dung):")

while True:
    s = input().strip()
    if s == "":
        break
    tup = tuple(map(str.strip, s.split(",")))
    ds.append(tup)

for i in range(len(ds) - 1):
    for j in range(i + 1, len(ds)):
        t1 = (ds[i][0], int(ds[i][1]), int(ds[i][2]))
        t2 = (ds[j][0], int(ds[j][1]), int(ds[j][2]))
        if t1 > t2:
            ds[i], ds[j] = ds[j], ds[i]

print(ds)
