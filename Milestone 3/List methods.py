#List methods
a = [10,25,35,45]
print("Original List:", a)  

a.clear()
print("List after clear():", a)

a = [10,25,35,45]
b = a.copy()
print("Copied List:", b)

a = [10,25,35,45,25,4,25]
print(a.count(25))

a = [10,25,35,45,25,4,25]
print(a.index(25))

print(len(a))

print(max(a))
print(min(a))

print('a =', a)
a.pop(0)
print('a after pop(0) =', a)
a.remove(25)
print('a after remove(25) =', a)

names = ['Ram']
print('names before append():', names)
names.append('Sam')
names.append('Ravi')
names.append('Kumar')

name2 = ["Sara", "Anita"]
names.extend(name2)
print('names after append() and extend():', names)

names.insert(0,"Suriya")
print('names after insert():', names)
print(list(range(5)))
print(list("Life is Beautiful"))

a = [10,50,100,25,85]
print('a before sort():', a)
a.sort()
print('a after sort():', a)
a.sort(reverse=True)
print('a after sort(reverse=True):', a)

a = ["Orange", "Apple", "Banana", "Mango"]
print('a before sort():', a)
a.sort()
print('a after sort():', a)
a.sort(reverse=True)
print('a after sort(reverse=True):', a)
 
