s ="I Like to play cricket !!! "
print("cricket" in s)
print("Fast" in s)

s = "I Like to play cricket !!!!!!!!!!!! "
print(s.count("!"))

s ="I Like to play cricket"
print(s.endswith("l"))

print(s.find("b"))

print(s.replace("f", "v"))

a = 'life is beautiful'
b = 'live happily'
print(a,b)
print(a + b)

#string formatting

#curly brackets
print('{} and {} are  best friends'.format('Rohit Sharma', 'Virat Kohli'))

print('{0} and {1} are  best friends'.format('Rohit Sharma', 'Virat Kohli'))
print('{1} and {0} are  best friends'.format('Rohit Sharma', 'Virat Kohli'))

quantity = 3
itemno = 567    
price = 49.95
myorder = "I want {} pieces of item {} for {} dollars."
print(myorder.format(quantity, itemno, price))

age = 21
txt = "My name is Siddhesh, and I am {}"
print(txt.format(age))