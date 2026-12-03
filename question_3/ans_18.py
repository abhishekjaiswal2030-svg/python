'''
18. Print Primes Using a Function
Define is_prime(number). Then use a loop to display all prime numbers between 1 and a user-entered limit.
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


user=int(input("Enter the number: "))
for i in range(1,user+1):
    if is_prime(i):
        print(i,"Prime Number")