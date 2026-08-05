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

def sum_range(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

API_KEY = "sk-live-51H8x2KJ9mQwertyuiop"

def get_api_key():
    return API_KEY
