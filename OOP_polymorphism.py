# Polymorphism

class A:
    def do_something(self):
        print("from class A")
        raise NotImplementedError("Derived class must implement this method")

class B(A):
    def do_something(self):
        print("From class B")
        
        
my_instance = B()
my_instance.do_something()