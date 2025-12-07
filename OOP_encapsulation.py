# Encapsulation

# Public
class A:
    def __init__(self, name):
        self.name = name

first_letter = A("A")
print(first_letter.name)


# Protected
class B:
    def __init__(self, name):
        self._name = name
second_letter = B("B")
print(second_letter._name)

# Private
class C:
    def __init__(self, name):
        self.__name = name #Private
    def say_third_letter(self):
        return f"{self.__name}"    
        
third_letter = C('C')
print(third_letter.say_third_letter())
        