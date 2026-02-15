# Functions in Python

'''#Positional Arguments
def add(x, y):
    print("Sum:", x + y)

add(5, 10) 
add(10, 5, 20)  # This will raise an error due to too many arguments'''


'''#Keyword Arguments
def message(name, surname):
    print("Hello", name, surname)

message(surname="Doe", name="John")
message("Jane", surname="Smith")
message("Alice", "Johnson", "Extra")  # This will raise an error due to too many arguments'''


'''#Default Arguments
def message(name = "Guest"):
    print("Hello", name)

message()
message("Siddhesh")'''


'''#Variable-length Arguments
def add(*numbers):
    total = 0
    for num in numbers:
        total += num
    print("Sum:", total)

add(20, 10.5)
add(1, 2, 3, 4, 5)
add()    '''