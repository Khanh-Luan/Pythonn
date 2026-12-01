import math

danh_sach_x = [math.pi, math.pi / 2, 4 * math.pi / 3]
ten_x = ["pi", "pi/2", "4*pi/3"]

for ten, x in zip(ten_x, danh_sach_x):
    gia_tri = math.sin(x)**2 + math.cos(x)**2
    # Sử dụng round hoặc math.isclose để tránh sai số dấu chấm động của máy tính
    ket_qua = round(gia_tri, 10) == 1
    print(f"Với x = {ten}: sin^2(x) + cos^2(x) = {gia_tri:.1f} == 1 -> {ket_qua}")
