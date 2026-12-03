'''
8. Number Triangle
For n rows, print the pattern shown for n = 4: 1 / 1 2 / 1 2 3 / 1 2 3 4.
'''
user=int(input("Enter the number: "))
for row in range(1, user + 1):
  for num in range(1, row + 1):
    print(num, end=" ")
  print()