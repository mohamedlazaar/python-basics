class Member:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def say_hello(self):
        return f"Hello {self.name}"
    
    @property   
    def age_in_days(self):
        return self.age * 365
    
first_member = Member("Mohamed", 25)
print(first_member.name)
print(first_member.age)
print(first_member.say_hello())
# print(first_member.age_in_days())

    
print(first_member.age_in_days)    
        