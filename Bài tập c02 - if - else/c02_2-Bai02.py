while True:
    Rating = float(input("Nhap danh gia: "))
    if Rating == 0.0 or Rating == 0.4 or Rating >= 0.6:
        break
    print("vui long nhap lai. ", end='')

if Rating == 0.0:
    print("Unacceptable Performance")
elif Rating == 0.4:
    print("Acceptable Performance")
else:
    print("Meritorious Performance")

tien_thuong = 2400 * Rating
print(f"Tien thuong: ${tien_thuong:.1f}")
