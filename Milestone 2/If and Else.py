'''electricity_rate = int(input("Enter the electricity in units: "))
if electricity_rate <= 100:
    bill_amount = electricity_rate * 2

elif electricity_rate <= 300: 
    bill_amount = electricity_rate * 3

else:
    bill_amount = electricity_rate * 5

print("The total electricity bill is:", bill_amount) '''


''' #Print Good Morning, Good Afternoon, or Good Evening based on time.
hour = int(input("Enter the hour of the day (0-23): "))

if 5 <= hour < 12:
    print("Good Morning")
elif 12 <= hour < 17:
    print("Good Afternoon")
else:
    print("Good Evening") '''


# Check whether a character is a vowel, consonant, digit, or special character.
char = input("Enter a single character: ")  

if char.lower() in 'aeiou':
    print("It is a vowel.")
elif char.isalpha():
    print("It is a consonant.")
elif char.isdigit():
    print("It is a digit.")
else:
    print("It is a special character.")     
    