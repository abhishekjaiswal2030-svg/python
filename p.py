# '''
# for i in range(0,5):
#  f=5
#  for j in range(0,f-i):
#   print("*",end=" ")
#  print()
# '''

# '''

# for i in range(0,5):
#  f=5
#  for k in range(0,f-i):
#   print("",end="")
#  for j in range(0,i):
#   print("*",end=" ")
#  print()
# '''

# '''
# for i in range(0,5):
#  f=5
#  for k in range(f-i):
#   print("",end=" ")
#  for j in range(0,i):
#   print("*",end=" ")
#  print()
# '''

# '''
# for i in range(0,10):
#  f=10
#  for k in range(0,f-i):
#   print("  ",end="")
#  for j in range(0,i):
#   print("*",end=" ")
#  print()
# '''
for i in range(1,6):
 for j in range(1,i+1):
  print(j,end=' ')
 print()

for i in range(1,6):
 for j in range(i):
  print(i,end=' ')
 print()

print()

for i in range(1,6):
  r=6
  for j in range(1,r-i+1):
   print(j,end=" ")
  print()


for i in range(1,6):
  r=6
  for j in range(1,r-i+1):
   print('  ',end=" ")
  print()
  for k in range(1,i):
   print('*',end='')