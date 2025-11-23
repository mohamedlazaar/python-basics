count = 10  #Global variable
def outer_function():
    count = 20  # Enclosing variable
    def inner_function():
        count = 30  # Local variable
        print("Inner function count:", count)  # Output: 30
    inner_function()
    print("Outer function count:", count)  # Output: 20
print("Global count:", count)  # Output: 10
outer_function()

name = "Global Name"
def outer_name():
    name= "local name"
    print("Outer name:", name)  # Output: local name
print("Global name:", name)  # Output: Global Name
outer_name()

def test():
    x= 'local x'
    print(x)  # Output: local x
    
test()
