import math
def is_songuyento(x):
    if x < 2:
        return False
    for i in range(2, int(math.sqrt(x))+1):
        if x % i == 0:
            return False
    return True

try:
    lst_songuyento = []
    lst = list(map(int, input("Nhap phan tu trong list: ").split()))
    for x in lst:
        if is_songuyento(x):
            lst_songuyento.append(x)
    print(lst_songuyento)
except ValueError:
    print("Gia tri nhap phai la so")