while True:
    n = int(input("Nhap so tu nhien n: "))
    if n >= 0:
        break
    print("Vui long nhap so tu nhien (n >= 0)!")

lst_tu_nhien = [i for i in range(n + 1)]
lst_binh_phuong = [i**2 for i in range(n)]

print(f"List so tu nhien tu 0 -> {n}: {lst_tu_nhien}")
print(f"List binh phuong cac so tu nhien nho hon {n}: {lst_binh_phuong}")
