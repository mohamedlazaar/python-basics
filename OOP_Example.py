class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0  #Default attribute value
    def get_descriptive_name(self):
        full_name = f"{self.year} {self.make} {self.model}"
        return full_name
    def read_odometer(self):
        print(f"This car has {self.odometer_reading} miles on it.")
    def update_odometer(self,mileage):
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")
    def increment_odometer(self, miles):
        self.odometer_reading += miles
        
mercedes = Car("Germany", "Mercedes Benz",2025)

print(mercedes.get_descriptive_name())
mercedes.read_odometer()
mercedes.update_odometer(100)
mercedes.read_odometer()
mercedes.increment_odometer(1000)
mercedes.read_odometer()

# -----------------------------------------------------------------------
# Exercice 1: 
# -----------------------------------------------------------------------

class Student:
    def __init__(self, name , age):
        self.name = name
        self.age = age
    def display_student_information(self):
        return f"Student {self.name} is {self.age} old"

student_one = Student("Mohamed", 26)    
print(student_one.display_student_information())


# -----------------------------------------------------------------------
# Exercice 2:
# -----------------------------------------------------------------------

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    def calc_value_products_instock(self):
        total_value = self.price * self.quantity
        return f"{self.name} with Total Value of ${total_value} in the stocks"
    
first_product = Product("macbook", 3000, 100)
print(first_product.calc_value_products_instock())    

















