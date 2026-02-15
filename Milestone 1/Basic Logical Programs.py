# even or odd
num = int(input('Enter the number : '))
if(num%2 == 0):
  print('Even')
else:
  print('odd')


# biggest of 3 numbers
a = int(input('Enter A : '))
b = int(input('Enter B : '))
c = int(input('Enter C : '))
if(a>b and a>c):
  print('A is the biggest number')
if(b>a and b>c):
  print('B is the biggest number')
if(c>a and c>b):
  print('C is the biggest number')  


# vote eligibility
print("Check the person is eligible to vote or not")
age=int(input("Enter your Age : "))
if age<18:
    print("Sorry, You are not eligible to Vote")
else:
    print("You are eligible to vote")  


# guess a number
print("Guess a Number: ")
num = input()

num = int(num)
if num>10 and num<20:
    print("\nCorrect Guess!")
else:
    print("\nIncorrect Guess!")


# check register no
regno = int(input("Enter Register no : "))
if regno in [101,105,109,106]:
    print("pass")
else:
    print("Fail")