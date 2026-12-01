inputList = list(map(int, input("Nhap cac phan tu cua list (cach nhau bang dau phay): ").split(",")))
inputTuple = tuple(map(int, input("Nhap cac phan tu cua tuple (cach nhau bang dau phay): ").split(",")))

outputList = inputList + list(inputTuple)
outputTuple = tuple(inputList) + inputTuple

print("outputList =", outputList)
print("outputTuple =", outputTuple)
