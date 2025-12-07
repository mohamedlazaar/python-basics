from abc import ABCMeta, abstractmethod


class Programming(metaclass = ABCMeta):
    @abstractmethod
    def has_oop(self):
        pass

class Python(Programming):
    def has_oop(self):
        return "Yes"

class Pascal(Programming):
    def has_oop(self):
        return "No"


first_one = Pascal()
print(first_one.has_oop())