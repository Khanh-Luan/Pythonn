# Project Snippet 3.1: What to Wear?

print("Welcome to the What to wear program!")

# Get temperature input
temp_str = input("What is the temperature today in Celsius?")
temp = int(temp_str)

# Get rain input
is_raining_str = input("Is it raining? (yes/no): ")
# Convert input to a boolean (True/False)
is_raining = is_raining_str.lower() == 'yes'

# Use conditionals to suggest clothing
if temp < 0:
    print("It's freezing! Wear a heavy coat, hat, and gloves.")
elif temp < 10: # Temp is between 0 and 9
    if is_raining: # Nested condition!
        print("It's cold and wet. Wear a warm waterproof jacket and maybe a")
    else:
        print("It's cold. Wear a warm jacket.")
elif temp < 20: # Temp is between 10 and 19
    if is_raining:
        print("It's cool and wet. Wear a light waterproof jacket.")
    else:
        print("It's cool. A sweater of light jacket is good.")
else: # Temp is 20 or higher
    if is_raining:
        print("It's warm but raining. Maybe an umbrella of light rain jacket.")
    else:
        print("It's warm! A t-shirt should be fine.")

print("Stay comfortable!")