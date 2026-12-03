'''
13. Function to Find the Maximum
Define a function find_max(a, b, c) that accepts three numbers and returns the largest. Take the values
from the user and display the result.
'''
def max_value(a,b,c):
    if a>b and a>c:
     return a
    elif b>a and b>c:
     return b
    elif c>a and c>b:
     return c
a=int(input("Enter the number: "))
b=int(input("Enter the number: "))
c=int(input("Enter the number: "))
print(max_value(a,b,c))
