# OOP
# syntax
# class Name:
#    Constructor => Do INstantiation [create Instance From a class]
#    Each Instance is Seperate Object
#    def __init__(self, other_data):
#        Body of function

class Member:
    # class Attributes
    not_allowed_names = ["test", "nothing"]
    users_total = 0
    
    # class Methodes:
    @classmethod
    def show_users_count(cls):
        print(f"We have {cls.users_total} Members")
    
    @staticmethod
    def say_hello():
        return "Hello Everyone"
    
    def __init__(self,first_name, middle_name,last_name, gender):
        self.fname = first_name
        self.mname = middle_name
        self.lname = last_name
        self.gender = gender
        Member.users_total += 1
    def full_name(self):
        return f"{self.fname} {self.mname}, {self.lname}"
    def name_with_title(self):
        if self.gender == "male":
         return f"Hello Mr {self.fname}"
        elif self.gender == "female":
          return f"Hello Miss {self.fname}"
        else:
            return f"${self.fname}"
    def get_full_info(self):
        return f"{self.name_with_title()} , your full name is : {self.full_name()}"
    
    def delete_member(self):
        Member.users_total -= 1 
        return f"{self.fname} Is deleted"
    
print(Member.users_total)
member_one = Member("mohamed", "lazaar", "Mohamed", "male")
member_two = Member("jack", "jack", "jack", "male")
member_three = Member("paul", "paula", "paul", "male")
print(Member.users_total)

print(member_two.delete_member())
print(Member.users_total)
print(Member.show_users_count())
print(Member.say_hello())
print(member_one.full_name())
print(member_one.get_full_info())

print(dir(Member))



#---------------------------------------------------------
# --- OOP => Magic Methods ---
# __init__ called auto when instantiating class
# self.__class__ the class to which a class instance belongs
# __str__ Gives a human Readable output of the object
# __len__ returns the length of the container
#         called when we use the Built-in len() function on the object


class Skill: 
    def __init__(self):
        self.skill = ["React", "Html", "css"]
    def __str__(self):
        return f"This is My skills => {self.skill}"
    def __len__(self):
        return len(self.skill)
profile = Skill()
print(profile)
print(len(profile))