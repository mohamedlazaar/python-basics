# # # constructors (__init__):

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
point = Point(3,4)
print(f"Point coordinates: ({point.x}, {point.y})")

# # --------------------------------------------------------------------------------------------

# # # Destructors: (__del__)
class File:
    def __init__(self, filename):
        self.filename = filename
        self.file = open(filename, 'r')
    
    def read_data(self):
        # with open(self.filename, 'r') as file:
        #     return file.read()
        return self.file.read()
    
    # def edit_data(self, editing):
    #     with open(self.filename, 'w') as file:
    #         file.write(editing)
    #         return "Write successful"
    def __del__(self):
        self.file.close()
        
        
file_obj = File('test.txt')
print(file_obj.read_data())
# print(file_obj.edit_data('new hello world'))
# print(file_obj.read_data())


# # --------------------------------------------------------------------------------------------
# # Magic Methods
# # __str__
# # __repr__
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"Name {self.name}, Age: {self.age}"
    
person = Person("Mohamed", 25)
print(person)


# # --------------------------------------------------------------------------------------------
# # class Inheritance and composition
# # inheritance
class Animal:
    def __init__(self, name):
        self.name = name 
    def make_sound(self):
        print("Generic animal sound")
    
class Dog(Animal):
    def __init__ (self, name, breed):
        super().__init__(name)
        # self.name = name
        self.breed = breed
    def make_sound(self):
        print("Woof !")

dog = Dog("Buddy", "Labrador")
print(dog.name)
dog.make_sound()

class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname
class Student(Person):
    def __init__(self, fname, lname, year):
        super().__init__(fname, lname)
        self.graduationyear = year

student_1 = Student('Mohamed', "lazaar", 2025)
print(student_1.firstname)
print(student_1.lastname)
print(student_1.graduationyear)

# # -------------------------------------------------------------
# # Composition as an alternative
class Car:
    def __init__(self, engine):
        self.engine = engine
    def start(self):
        self.engine.start()
class Engine:
    def start(self):
        print("Engine starting ....")
car = Car(Engine())
car.start()       
# # 
# # 
# # ------------------------------------------------------------- 
# #  Exercice 1:
class Person: 
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"Name: {name}, Age: {age}")
    def __del__(self):
        print(f"Person object deleted. Goodbye, {self.name}!")
        
        
person_1 = Person("mohamed",   25)
del person_1

# # ------------------------------------------------------------
# # Exercice 2:
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    def __str__(self):
        return f"{self.title} {self.author} {self.pages}"
    def __repr__(self):
        return f"{self.__class__.__name__}: title {self.title}, author {self.author}, pages number {self.pages}"

book_1 = Book("Rich Dad Poor Dad", "Robert kioysaki", 400)
print(book_1)

# # ------------------------------------------------------------
# # Exercice 3:
class Animal:
    def __init__(self, name):
        self.name = name
    def eat(self):
        print('eat')
    def sleep(self):
        print('sleep')

class Dog(Animal):
    def __init__(self, name):
     super().__init__(name)
    def eat(self):
       print(f"{self.name} eat something")
    def sleep(self):
        print(f"{self.name} sleep 8 hours")
    def bark(self):
        print(f"{self.name} bark")
        
animal = Animal("generic animal")
animal.eat()
animal.sleep()

dog = Dog("Rockyy")
dog.eat()
dog.sleep()
dog.bark()

# # ---------------------------------------------------
# # Exercice 4:
import math
class Shape:
    def area(self):
        ...
class Reactangle(Shape):
    def __init__(self, height, width):
        self.height = height
        self.width = width
    def area(self):
        return self.height * self.width
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * (self.radius ** 2)
    
shapes = [Reactangle(20,30), Circle(90)]


for shape in shapes:
    print(f"Area: {shape.area()}")

# # ---------------------------------------------------
# # Exercice 5:
class Employee: 
    count = 0
    def __init__(self,name, salary):
        self.name = name
        self.salary = salary
        Employee.count += 1
        
    @classmethod
    def get_employee_count(cls):
        return cls.count
    
    @staticmethod
    def is_valid_salary(salary):
        return salary > 0

employee_1 = Employee("jack", 3000)
employee_2 = Employee("patrick", 1000)

print(Employee.is_valid_salary(6000))
print(Employee.get_employee_count())

# # ---------------------------------------------------
# # Exercice 6:
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
    # @property
    # def balance(self):
    #     return self.__balance
    def deposit(self, amount):
        if amount > 0:
         self.__balance += amount 
    def withdraw(self,  amount):
        if amount <= self.__balance:
            self.__balance -= amount
    def get_balance(self):
        return self.__balance
    
    
b1 = BankAccount("mohamed", 2000)
b1.deposit(100)
print(b1.get_balance())
b1.withdraw(300)
print(b1.get_balance())




# # --------------------------------------------------
# # Method Resolution Ordre (MRO)

class A:
    def greet(self):
        return "Hello from class A"
class B(A):
    def greet(self):
        return "Hello from class B"
class C(A):
    def greet(self):
        return "Hello from class C"
    
class D(B, C):
    pass

obj_d = D()
print(obj_d.greet())


# --------------------------------------------------
# Polymorphism

class Duck:
    def quack(self):
        return "Duck quacks"
class Person:
    def quack(self):
        return "Person imitate Duck"
# Polymorphic behavior using duck typing
def make_sound(obj):
    return obj.quack()

duck_obj = Duck()
person_obj = Person()
print(make_sound(duck_obj))
print(make_sound(person_obj))


# # ---------------------------------------------------
# # Exercice 7:
class Shape:
    def calculate_area(self):
        ...
        
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def calculate_area(self):
        return self.width * self.height

rec_1 = Rectangle(10, 5)
print(rec_1.calculate_area())

# # ---------------------------------------------------
# # Exercice 8:
class Bird:
    def fly(self):
        print('can fly')
class Mammal:
    def run(self):
        print('can run')
class Bat(Bird, Mammal):
    pass

bat1 = Bat()
bat1.fly()
bat1.run()


# # ---------------------------------------------------
# # Exercice 9:
class Dog:
    def make_sound(self):
        return "Woof"
class Cat:
    def make_sound(slef):
        return "Mewo"
class Bird:
    def make_sound(self):
        return "tiwtiw"
        
def let_them_speak(obj):
    return obj.make_sound()

dog= Dog()
cat = Cat()
bird = Bird()

print(let_them_speak(dog))
print(let_them_speak(cat))
print(let_them_speak(bird))

# ---------------------------------------------------
# Exercice 10:
class Book:
    total_books = 0
    def __init__(self, title):
        self.title = title 
        Book.total_books += 1
    @classmethod
    def display_total_books(cls):
        return cls.total_books

book1 = Book("Rich Dad Poor Dad")
book2 = Book("Psycologie of money")
book3 = Book("first dollar")

print(Book.total_books)
print(Book.display_total_books())

# ---------------------------------------------------
# Exercice 11:
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b
    @staticmethod
    def multiply(a, b):
        return a * b

print(Calculator.add(4, 5))
print(Calculator.multiply(4, 5))