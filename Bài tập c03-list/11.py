def sap_xep(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if arr[i] < 0 and arr[j] < 0 and arr[i] > arr[j]:
                arr[i], arr[j] = arr[j], arr[i]
            if arr[i] > 0 and arr[j] > 0 and arr[i] < arr[j]:
                arr[i], arr[j] = arr[j], arr[i]
    return arr


lst = list(map(int, input().split()))
print(sap_xep(lst))

