'''
10. Prime Numbers in a Range
Accept two integers start and end. Use nested loops to print all prime numbers in that inclusive range.
'''
start = int(input("Enter the start number: "))
end = int(input("Enter the end number: "))

for m in range(start, end + 1):
    div = 0
    for i in range(1, m + 1):
        if m % i == 0:
            div += 1
    if div == 2:
        print(m, "Prime")