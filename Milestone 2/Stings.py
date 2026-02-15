'''#reverse a string
string = str(input("Enter a string: "))
reversed_string = string[::-1]
print("Reversed string is:", reversed_string)'''

# check if input string  vowel or consonant
vowels = "aeiouAEIOU"
string = str(input("Enter a string: "))
if string in vowels:
    print("The string is a vowel.")
else:
    print("The string is a consonant.")