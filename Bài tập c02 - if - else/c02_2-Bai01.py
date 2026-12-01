Letter = str(input("Nhap diem chu: ")).strip()
if Letter == "A+" or Letter == "A":
    print(4.0)
elif Letter == "A-":
    print(3.7)
elif Letter == "B+":
    print(3.3)
elif Letter == "B":
    print(3.0)
elif Letter == "B-":
    print(2.7)
elif Letter == "C+":
    print(2.3)
elif Letter == "C":
    print(2.0)
elif Letter == "C-":
    print(1.7)
elif Letter == "D+":
    print(1.3)
elif Letter == "D":
    print(1.0)
elif Letter == "F":
    print(0)
else:
    print("Yeu cau nhap lai")
