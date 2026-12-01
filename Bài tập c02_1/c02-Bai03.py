average = 0
while True:
    n = int(input("Nhập một số từ 100 đến 999: "))
    if 100 <= n <= 999:
        break       
    print("Không hợp lệ. ", end="") # end="" để không xuống dòng
while n > 0:
    average += (n%10)
    n //= 10
print(f"{average / 3:.2f}")
