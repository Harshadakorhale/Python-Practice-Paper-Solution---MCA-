class InvalidInput(Exception):
    pass

def factorial(n):
    if n < 0:
        raise InvalidInput("Invalid Input")
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

# Main program
try:
    num = int(input("Enter a number: "))
    print("Factorial:", factorial(num))
except InvalidInput as e:
    print(e)
