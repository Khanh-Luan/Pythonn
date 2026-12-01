while True:
    n = int(input("Nhap so nguyen duong n: "))
    if n > 0:
        break
    print("Vui long nhap so nguyen duong!")

# Tong 1: S(n) = 1/(1*2) + 1/(2*3) + ... + 1/(n*(n+1))
s1 = 0
for i in range(1, n + 1):
    s1 += 1 / (i * (i + 1))

# Tong 2: S(n) = 1/2 + 3/4 + 5/6 + ... + (2n+1)/(2n+2)
s2 = 0
for i in range(0, n + 1):
    s2 += (2 * i + 1) / (2 * i + 2)

print(f"Tong 1 = {s1}")
print(f"Tong 2 = {s2}")
