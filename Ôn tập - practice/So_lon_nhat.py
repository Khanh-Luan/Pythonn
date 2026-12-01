s = input()
ds_so = []
so_tam = ""
for x in s + 'a':
    if x.isdigit():
        so_tam += x
    else:
        if so_tam != "":
            n = int(so_tam)
            if n not in ds_so:
                ds_so.append(n)
            so_tam = ""
print(max(ds_so))