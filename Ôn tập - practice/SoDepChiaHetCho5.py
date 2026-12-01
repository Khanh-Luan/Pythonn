# n = int(input())
# cnt = 0
# for i in range(n):
#     s = input().strip()
#     if s[-1] == '0' or s[-1] == '5':
#         tong = 0
#         for ch in s:
#             tong += int(ch)
#         if tong % 5 == 0:
#             cnt += 1
# print(cnt)

# xài đệ quy
def tong_chu_so(s):
    return sum(map(int, s))

def so_dep(n):
    if n == 0:
        return 0
    
    s = input().strip()
    dem = 0
    if s[-1] == '0' or s[-1] == '5':
        if tong_chu_so(s) % 5 == 0:
            dem = 1
            
    return dem + so_dep(n - 1)

n = int(input())
print(so_dep(n))
