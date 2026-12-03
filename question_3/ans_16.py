'''
16. Function to Count Digits
Define count_digits(number) that returns the number of digits in an integer. Do not convert the number to a string.
'''
def count_digits(number):
    count = 0
    while number > 0:
        number = number // 10
        count += 1
    return count

n = int(input("Enter the number: "))
print(count_digits(n))