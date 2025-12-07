import csv
class Item:
    price_rate = 0.2
    all = []
    def __init__(self, name: str, price: int, quantity=0):
        # make sure the price and quantity are > or = to 0
        assert price >= 0
        assert quantity >= 0
        # inital state
        self.__name = name
        self.price = price
        self.quantity = quantity
        
        Item.all.append(self)
    def calculate_total(self):
        return self.price * self.quantity
    def applyDiscount(self):
        self.price = self.price * self.price_rate
    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, value):
        self.__name = value
        
    # classMethod
    @classmethod
    def instantiate_from_csv(cls):
        with open('items.csv', 'r') as f:
           reader = csv.DictReader(f)
           items = list(reader)
        
        for item in items:
            Item(name=item.get('name'), price= float(item.get('price')), quantity=int(item.get('quantity')))
    
    
    # staticMethods

    
    
    
    def __repr__(self):
        return f"Item('{self.name}', {self.price},  {self.quantity})"
    
Item.instantiate_from_csv()

print(Item.all)


item1= Item('phone', 100, 4)
# item2 = Item('laptop', 500, 5)
# print(item1.price)
# print(item1.applyDiscount())
# print(item1.price)
item1.name = "hello"
print(item1.name)