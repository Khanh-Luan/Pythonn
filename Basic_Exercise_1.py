# Hoán đổi số không cần biến thứ ba
x = int(input("Enter the first number: "))
y = int(input("Enter the second number: "))

print (x,y)

x = x + y
y = x - y
x = x - y

print (x,y)