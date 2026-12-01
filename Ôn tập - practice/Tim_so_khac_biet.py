day_so = list(map(int, input().split()))
liet_ke = {}
for so in day_so:
    if so in liet_ke:
        liet_ke[so] += 1 
    else:
        liet_ke[so] = 1

for so, so_lan in liet_ke.items():
    if so_lan == 1:
        print(so)
        break
