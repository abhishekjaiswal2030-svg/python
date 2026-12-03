'''
4. Reverse a Number
Accept an integer and reverse its digits using a while loop. Display the reversed number.
'''
num =  int(input("Enter:"))#5

rev = 0

while num > 0:
    rem = num % 10
    rev = rev * 10 + rem
    num = num // 10

print("Reverse number:", rev)