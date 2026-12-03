'''
15. Function to Calculate Factorial
Define factorial(n) that returns the factorial of a non-negative integer. Call the function from the main program and display the result.
'''
def factorial(n):
    if n >= 0:
        fact = 1
        for i in range(1, n + 1):
            fact = fact * i
        return fact
    else:
        return "Give positive number"

n = int(input("Enter the number: "))
print(factorial(n))
print("Factorial: ",factorial(n))