nut = 0
while True:
    n = int(input("Nhập vào số xe gồm 5 chữ số: "))
    if 10000 <= n <= 99999:
        break
    print("Không hợp lệ. ", end="")
while n > 0:
    nut += n % 10
    n //= 10
    if nut >= 10:
        nut -= 10
print(nut)