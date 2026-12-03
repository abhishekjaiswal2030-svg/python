'''
17. Function to Check Prime
Define is_prime(number) that returns True if the number is prime and False otherwise. Test it with a number entered by the user.
'''
def is_prime(N):
    div = 0
    for i in range(1, N + 1):
        if N % i == 0:
            div += 1
    if div == 2:
        return True
    else:
        return False


num = int(input("Enter a number: "))

if is_prime(num):
    print(num, "is a prime number")
else:
    print(num, "is not a prime number")