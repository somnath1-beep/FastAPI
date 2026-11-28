def sum(n1:int, n2:int):
    return n1+n2

def subtract(n1:int, n2:int):
    return n1-n2

def multiply(n1:int, n2:int):
    return n1*n2

def divide(n1:int, n2:int):
    if n2 == 0:
        raise ValueError("Cannot divide by zero.")
    return n1/n2
