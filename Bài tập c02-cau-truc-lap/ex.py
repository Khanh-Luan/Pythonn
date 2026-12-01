# nhập số nguyên dương n
n = int(input('Nhập số nguyên dương n: '))
origin = n
sum = 0
while n > 0:
   x = n % 10
   sum += x
   n = int(n / 10)
print('Tổng các chữ số của {0} là {1}'.format(origin, sum))