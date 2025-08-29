def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    # BUG 2: wrong logic (uses addition instead of multiplication)
    return a + b  

def divide(a, b):
    # BUG 1: should raise ZeroDivisionError, but currently returns 0
    if b == 0:
        return 0
    return a / b
