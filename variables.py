# Variable = A container for a value (string, integer, float, boolean)
#            A variable behaves as if it was the value it contains
# Strings
first_name = "Luan"
food = "Bun thit nuong"
email = "Luan2007@fake.com"

print (f"Hello {first_name}")
print (f"You like {food}")
print (f"Your email is {email}\n")
#====================#
# Integers
age = 18
quantity = 3
num_of_students = 45

print(f"You are {age} years old")
print(f"You are buying {quantity} items")
print(f"Your class has {num_of_students} students\n")
#====================#
# Float
price = 10.36
gpa = 3.2
distance = 6.7

print(f"The price is ${price}")
print(f"Your gpa is: {gpa}")
print(f"You ran {distance}km\n")
#===================#
# Boolean
is_student = True
if is_student:
 print ("You are a student")
else:
 print ("You are NOT a student")