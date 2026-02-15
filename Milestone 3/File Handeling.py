#File handeling in python
'''file = open("meeting link.txt","r")
for each in file:
    print(each)  '''

file = open('JAN_27.txt','w')
file.write("This is the write command")
file.write("It allows us to write in a particular file")
file.close()