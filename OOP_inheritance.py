#  INHERITANCE  

class Food: 
    def __init__(self, name, price):
        self.name = name
        self.price = price
        print(self.name)
    def eat(self):
        print("eat from base")
class Apple(Food):
    def __init__(self, name, price, amount):
        # Food.__init__(self, name)
        super().__init__(name, price)
        self.amount = amount
        print(f"{self.name}, Price: {price} , Amount: {self.amount}")
        
# food_one = Food("pizza")
food_two = Apple("apple", 20, 100)



# -----------------------------------------
# Multiple Inheritance

class BaseOne:
    def __init__(self):
        print('base one')
    def func_1(self):
        print("function 1")
class BaseTwo:
    def __init__(self):
        print('base two')
    def func_2(self):
        print("function 2")
class Derived(BaseOne, BaseTwo):
    pass
my_variable = Derived()
print(Derived.mro())
my_variable.func_1()
my_variable.func_2()