# SET
names = {"Ram", "Sam", "Ravi"}
print("Original Set:", names)
print(type(names))

for name in names:
    print(name)

names.add("Sara")
print("Set after add():", names)

a = {"Kumar","Sundar","Suresh"}
names.update(a)
print("Set after update():", names)

names.remove("Sara")
print("Set after remove():", names)

names.discard("Suresh")
print("Set after discard():", names)

names.pop()
print("Set after pop():", names)

names.clear()
print("Set after clear():", names)

del names

a ={1,2,3,4}
b = {'a','b','c','d'}
c = a.union(b)
print("Union of a and b:", c)

a.update(b)
print("a after update with b:", a)

a = {1,2,3,4,5}
b = {5,6,7,8,9}
c = a.intersection(b)
print("Intersection of a and b:", c)

c = a.symmetric_difference(b)
print("Symmetric Difference of a and b:", c)

