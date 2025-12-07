
# -------------------------------------------------------
# Test 1
# -------------------------------------------------------
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages 
    def book_details(self):
        return f"Book name: {self.title}, Book author: {self.author}, Book Number of pages: {self.pages}"

first_book = Book("Rich Dad Poor Dad", "Robert Kiyosaki", 350)
print(first_book.book_details())

# -------------------------------------------------------
# Test 2
# -------------------------------------------------------
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self._balance -= amount
        else:
            return f"Your balance is ${self.get_balance()}, you need to deposit"

    def get_balance(self):
        return self._balance
    
first_owner = BankAccount("mohamed", 10)
print(first_owner.get_balance())
print(first_owner.withdraw(1000))
print(first_owner.get_balance())


# -------------------------------------------------------
# Test 3
# -------------------------------------------------------     

class Rectangle:
    def __init__(self, width, length):
        self.width = width
        self.length = length
    def calc_area(self):
        area = self.length * self.width
        return f"The area of this rectangle is {area}"

first_rectangle = Rectangle(120, 20)
print(first_rectangle.calc_area())

# -------------------------------------------------------
# Test 4
# -------------------------------------------------------    

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    def car_informations(self):
        return f"This car is from the brand {self.brand}, and has model of {self.model} {self.year}"

audi_car = Car("audi", "rs7", 2024)
print(audi_car.car_informations())


# -------------------------------------------------------
# Test 5
# -------------------------------------------------------    
import math
class Circle:
    def __init__(self, radius):
        self.radius = radius
    def calc_area(self):
        if self.radius > 0:
          circle_area = math.pi * ( self.radius ** 2)
          return f"The area of the circle: {circle_area}"
        else:
            raise ValueError("radius cannot be negative")
    def calc_circumference(self):
        if self.radius >0:
            circle_circumference = 2 * math.pi * self.radius
            return f"The circumference of the circle is {circle_circumference}"
        else:
            raise ValueError("radius cannot be negative")   

circle = Circle(20)
print(circle.calc_area())
print(circle.calc_circumference()) 
    

# -------------------------------------------------------
# Test 6
# -------------------------------------------------------    

class Library:
    books = ["Rich Dad Poor dad",  "psychology of money"]
    def __init__(self):
        self.books = Library.books
    def Add_book(self, new_book):
         self.books.append(new_book)
    def Remove_book(self, remove_book):
       self.books.remove(remove_book)
    def Search_book(self, search__book):
        for book in self.books:
            if book.lower() == search__book.lower():
                return f"book was found {search__book}"
        return "your book wasn't founded"   
      
        
book = Library()
book.Add_book('new')
print(book.books)
print(book.Search_book('test'))



# -------------------------------------------------------
# Test 7
# -------------------------------------------------------  

class Employee:
    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department
    def increase_salary(self, increase_percentage):
        self.salary += (self.salary * (increase_percentage / 100))
        return f"{self.name} Your salary has been increased by {increase_percentage}% ,and now it's {self.salary}"

employee_1= Employee("haitam", 20000, "marketing")
print(employee_1.increase_salary(20)) 


# -------------------------------------------------------
# Test 8
# -------------------------------------------------------  
class ShoppingCart:
    cart = [
        {"name": "banana", "price": 20, "quantity": 1},
        {"name": "apple", "price": 10, "quantity": 2},
        {"name": "orange", "price": 50, "quantity": 4}
    ]

    def __init__(self):
        self.cart = ShoppingCart.cart.copy()

    def calc_costs(self):
        total = 0
        for item in self.cart:
            cost = item["price"] * item["quantity"]
            total += cost
            print(f"{item['name']} - ${item['price']} x {item['quantity']} = ${cost}")

        print(f"\nTotal cost: ${total}")


first_cart = ShoppingCart()
first_cart.calc_costs()

# -------------------------------------------------------
# Test 9
# -------------------------------------------------------  

class Tempreature:
    def __init__(self, temp):
        self.temp = temp
    def convertToCel(self):
        temp_cel = (self.temp - 32) * 5/9
        return f"temprature in celcius : {temp_cel}"
    def convertToFah(self):
        temp_fah = (self.temp * 9/5) + 32
        return f"temprature in fahrenheit {temp_fah}"

new_york_temp = Tempreature(40) 
print(new_york_temp.convertToCel())
print(new_york_temp.convertToFah())

# -------------------------------------------------------
# Test 10
# -------------------------------------------------------  