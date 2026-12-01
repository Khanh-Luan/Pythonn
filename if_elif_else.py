temperature = 22

if temperature > 25:
    print("It's hot")
elif temperature > 20: # This is checked if the first if is false
    print("It's warm")
else: # This runs if both if and elif are False
    print("It's cool")
#-------------------------------------------------
x = 10
y = 5

print(x == y) # Output: False 
print(x != y) # Output: True
print(x > y) # Output: True
#-------------------------------------------------
age = 25
has_id = True
if age >= 18 and has_id:
    print("You can enter the club.")

if age < 18 or not has_id:
    print("You cannot enter the club.")
#------------------------------------------------
# Another example with or

is_student = True
is_senior = False

if is_student or is_senior:
    print("You get a discount.")
#------------------------------------------------
# Check positive/negative

num_str = input("Enter a number: ")
num = int(num_str)

if num > 0:
    print("This is a positive number.")
elif num < 0:
    print("This is a negative number.")
else:
    print("This number is zero.") 