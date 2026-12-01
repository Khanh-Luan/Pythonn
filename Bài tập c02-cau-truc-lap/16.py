while True:
    n = int(input("Nhap so nguyen duong n: "))
    if n > 0:
        break
    print("Vui long nhap so nguyen duong!")

# Tong 1: S(n) = 1 + 1/(1+2) + 1/(1+2+3) + ... + 1/(1+2+...+n)
s1 = 0
mau_1 = 0
i = 1
while i <= n:
    mau_1 += i
    s1 += 1 / mau_1
    i += 1

# Tong 2: S(n) = 1/(1*2) + 1/(2*3) + ... + 1/(n*(n+1))
s2 = 0
i = 1
while i <= n:
    s2 += 1 / (i * (i + 1))
    i += 1

# Tong 3: S(n) = 1/2 + 2/3 + 3/4 + ... + n/(n+1)
s3 = 0
i = 1
while i <= n:
    s3 += i / (i + 1)
    i += 1

# Tong 4: S(n) = 1/2 + 3/4 + 5/6 + ... + (2n+1)/(2n+2)
s4 = 0
i = 0
while i <= n:
    s4 += (2 * i + 1) / (2 * i + 2)
    i += 1

print(f"Tong 1 = {s1}")
print(f"Tong 2 = {s2}")
print(f"Tong 3 = {s3}")
print(f"Tong 4 = {s4}")
