lst = list(map(int, input("Nhap phan tu mang: ").split()))
lst_koTrungLap = []

for x in lst:
    if x not in lst_koTrungLap:
        lst_koTrungLap.append(x)
print(lst_koTrungLap)