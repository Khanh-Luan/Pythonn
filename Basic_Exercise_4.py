# # Kiểm tra số nguyên tố
# def is_prime(n):
#     # Số nhỏ hơn 2 không phải số nguyên tố
#     if n < 2:
#         return False

#     # Duyệt từ 2 đến căn bậc hai của n
#     # Ví dụ: n = 25
#     # sqrt(25) = 5
#     # range(2, 6) sẽ kiểm tra: 2, 3, 4, 5
#     for i in range(2, int(n**0.5) + 1):

#         # Nếu n chia hết cho i
#         # tức là n có thêm một ước khác 1 và chính nó
#         if n % i == 0:
#             return False    # Không phải số nguyên tố

#     # Nếu kiểm tra hết mà không tìm thấy ước nào
#     return True             # Là số nguyên tố
# for n in [1, 2, 7, 9, 10, 17]:
#     print(n, is_prime(n))


n = int(input("Nhap so nguyen n: "))
if n < 2:
    print("Khong phai so nguyen to")
i = 2
is_prime = True
while i <= (n**0.5)+1:
    if n%i==0:
        is_prime = False
        break
    i += 1
if is_prime == True:
    print("n la so nguyen to")
else: 
    print("Khong phai la so nguyen to")
    