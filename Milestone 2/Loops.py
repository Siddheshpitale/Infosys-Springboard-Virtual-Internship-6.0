'''#While loop
i = 1
while i <= 10:
    print(i)
    i += 1 '''

'''#even number
i = 2
while i <= 20:
    print(i)
    i += 2 '''

'''#factorial number
num = int(input("Enter a number: "))  
factorial = 1
i = 1
while i <= num:
    factorial *= i
    i += 1
print("The factorial of", num, "is:", factorial)  '''

'''#range function
print(list(range(1,11)))
print(list(range(1,11,2))) '''

'''#for loop
for x in 'Siddhesh':
  print(x) '''

'''#for loop inside list
word = ['A','B','C','D','E']
for x in word:
  print(x) '''

'''#table using for loop
table=int(input('Enter the table:'))
for x in range(1,11):
  print(table,'*', x, '=' ,x*table)'''

'''#nested for loop
color = ['1','2','3']
fruits = ['Apple','Banana','Cherry']
for x in color:
  for y in fruits:
    print(x,y) '''

'''#continue statement
for x in 'siddhesh':
  if x == 'd':
    continue
  print(x)'''

#break statement
for x in 'siddhesh':
  if x == 'e':
    break
  print(x)