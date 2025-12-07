# Getters && Setters

class Member:
    def __init__(self, name):
        self.__name = name #Private
    def say_third_letter(self):
        return f"{self.__name}"    
    def get_name(self):
        return self.__name
    def set_name(self, new_name):
        self.__name = new_name
        
third_letter = Member('C')
print(third_letter.say_third_letter())
print(third_letter.get_name())
print(third_letter.set_name("Abbas"))
print(third_letter.get_name())