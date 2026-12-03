'''
14. Function to Check Even or Odd
Define a function is_even(number) that returns True if the number is even and False otherwise. Use it to check a user-entered number.
'''
def is_even(number):
 if number%2==0:
    return True
 else:
    return False

user=int(input("Enter the number: "))
print(is_even(user))