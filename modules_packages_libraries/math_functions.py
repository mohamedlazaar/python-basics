# math_functions.py (module)

def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b

def divide(a, b):
    """Return the division of two numbers."""
    if b == 0:
        raise ZeroDivisionError("you can't divide by 0")
    return a / b