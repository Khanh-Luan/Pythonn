names = ["Alice", "Bob", "Charlie"]
for name in names:
    print("Hello, " + name)
#-------------------------------------

for i in range(1,6):
    print("This will print 5 times!")
#-------------------------------------

count = 0
while count < 3:
    print("Count is:", count)
    count = count + 1 # Or count += 1
#-------------------------------------

numbers = [1, 5, 8, 12, 7, 15]
search_for = 7

for num in numbers:
    print("Checking:", num)
    if num == search_for:
        print("Found it!", search_for)
        break # Exit the loop now!
    print("Not found yet.") # This line is skipped after break
#---------------------------------------

numbers = [1, -2, 5, -8, 10]

for num in numbers:
    if num < 0:
        print("Skipping negative number:", num)
        continue # Skip the rest of this iteration
    print("Processing positive number:",num)
#-------------------------------------------


