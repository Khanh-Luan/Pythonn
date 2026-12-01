while True:
    lst = list(map(float, input("Nhap nhiet do 7 ngay trong tuan: ").split()))
    if len(lst) == 7:
        break
    print("Khong hop le! chi nhap 7 ngay")
nhiet_do_trungbinh = sum(lst) / len(lst)
print(f"Nhiet do trung binh trong tuan: {nhiet_do_trungbinh:.2f} do C")
nhiet_do_lonhon_nhiet_do_trungbinh = [x for x in lst if x > nhiet_do_trungbinh]
print(len(nhiet_do_lonhon_nhiet_do_trungbinh))
