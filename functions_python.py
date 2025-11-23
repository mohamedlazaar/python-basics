#  ==================== functions in python ====================

# Simple function to greet a user
def greet(name):
    print(f"Hello, {name}!")

greet(input("Enter your name: "))


# Anonymous function (lambda)   
add = lambda x, y: x + y
print("Sum:", add(5, 3))


# function with return value
def calculate_area(length, width):
    area = length * width
    return area
area = calculate_area(10, 5)
print("Area:", area)


# function with optional parameter
def user_info(name, age=None): 
    print(f"Name: {name}")
    if age:
        print(f"Age: {age}")
user_info(name="Alice", age=30)


# function with default parameter
def greet(name="World"):
    print(f"Hello, {name}!")
greet()
greet("Alice")    


# Simple function to square a number
def square(number):
    return number * number
squared_value = square(4)
print("Squared Value:", squared_value)


# Variable scope example
count = 0 
def increment():
    count += 1
    increment()

print("Count:", count)   


# Global keyword example
count = 0 
def increment_global():
    global count
    count += 1
increment_global()
print("Count:", count)   

for i in range(5):
    increment_global()
    print("Count after loop:", count)


# check the even and odd number
def check_even_odd():
    number = int(input("Enter a number: "))
    if number % 2 == 0:
        check = "Even"
        print(check)
    else:
        check = "Odd"
        print(check)
    return check

check_even_odd()

