# Typecasting = the process of converting a variable from one data type to another
#               str(), int(), float(), bool()

name = "Khanh Luan"
age = 18
gpa = 3.2
number = 7
is_student = True

print (type(name))
print (type(age))
print (type(gpa))
print (type(is_student))

gpa = int(gpa)
print(gpa)    # output = 3
#-----------------------------
age = float(age)
print(age)    # output = 18.0
#-----------------------------
number = str(number)
number += "1"
print(number) # output = 71
#----------------------------
name = bool(name)
print(name) # output = True