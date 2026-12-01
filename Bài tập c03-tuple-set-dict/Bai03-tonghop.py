hoat_dong = {
    "Hoc": 0,
    "Ngu": 0,
    "The duc": 0,
    "Choi": 0,
    "Di chuyen": 0
}

while True:
    print("\n--- QUAN LY THOI GIAN TRONG NGAY ---")
    print("1. Nhap them thoi gian (phut)")
    print("2. Thong ke thoi gian cac hoat dong (theo gio)")
    print("3. Xem 2 hoat dong nhieu nhat va 2 hoat dong it nhat")
    print("0. Thoat")
    chon = input("Chon chuc nang: ").strip()

    if chon == "1":
        print("Cac hoat dong hien co:", list(hoat_dong.keys()))
        ten = input("Nhap ten hoat dong: ").strip()
        phut = float(input("Nhap so phut can them: "))
        if ten in hoat_dong:
            hoat_dong[ten] += phut
        else:
            hoat_dong[ten] = phut
        print(f"Da cap nhat '{ten}': {hoat_dong[ten]} phut")

    elif chon == "2":
        print("Thong ke thoi gian cac hoat dong (tinh theo gio):")
        for ten, phut in hoat_dong.items():
            gio = phut / 60
            print(f"{ten}: {gio:.1f} gio")

    elif chon == "3":
        ds_items = list(hoat_dong.items())
        for i in range(len(ds_items) - 1):
            for j in range(i + 1, len(ds_items)):
                if ds_items[i][1] > ds_items[j][1]:
                    ds_items[i], ds_items[j] = ds_items[j], ds_items[i]

        print("2 hoat dong lam nhieu nhat:")
        if len(ds_items) >= 2:
            print(f"  1. {ds_items[-1][0]}: {ds_items[-1][1] / 60:.1f} gio ({ds_items[-1][1]} phut)")
            print(f"  2. {ds_items[-2][0]}: {ds_items[-2][1] / 60:.1f} gio ({ds_items[-2][1]} phut)")
        else:
            print("  Khong du 2 hoat dong.")

        print("2 hoat dong lam it nhat:")
        if len(ds_items) >= 2:
            print(f"  1. {ds_items[0][0]}: {ds_items[0][1] / 60:.1f} gio ({ds_items[0][1]} phut)")
            print(f"  2. {ds_items[1][0]}: {ds_items[1][1] / 60:.1f} gio ({ds_items[1][1]} phut)")
        else:
            print("  Khong du 2 hoat dong.")

    elif chon == "0":
        print("Tam biet!")
        break
    else:
        print("Lua chon khong hop le! Vui long chon lai.")
