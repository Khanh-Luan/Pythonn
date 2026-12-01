n = int(input())
a = []
for i in range(n):
    x = int(input())
    a.append(x)

mang_chan = []
mang_le = []
for x in a:
    if x % 2 == 0:
        mang_chan.append(x)
    else:
        mang_le.append(x)

print(mang_chan)
print(mang_le)