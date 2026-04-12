# https://github.com/nickyj305-sys/Lab-11-NP-SK
# Partner 1: Suho Ko
# Partner 2: Nicolas Parra

import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def logarithm(a, base):
    if base <= 0 or base == 1:
        raise ValueError("Invalid base")
    if a <= 0:
        raise ValueError("Invalid argument")
    return math.log(a, base)

def hypotenuse(a, b):
    return math.sqrt(a**2 + b**2)

def square_root(a):
    if a < 0:
        raise ValueError("Cannot take sqrt of negative number")
    return math.sqrt(a)
