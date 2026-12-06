#---------------------------------------------------#

# Even Odd
def even_odd(N):
 if N%2==0:
    return(N,':even')
 else:
    return (N,':odd')

#---------------------------------------------------#

# Positive Negative Zero
def check_num(N):
 if N>0:
    return(N,':positive')
 elif N<0:
    return('N,:negative')
 else:
    return(N,':zero')

#---------------------------------------------------#

# list count(length)
def length(v_name):
 count=0
 for i in v_name:
  if i!=None:
   count+=1
 return count

#---------------------------------------------------#

#Prime Number
def is_prime(N):
    div = 0
    for i in range(1, N + 1):
        if N % i == 0:
            div += 1
    if div == 2:
        return True
    else:
        return False

#---------------------------------------------------#

#Factorial
def factorial(N):
    if N >= 0:
        fact = 1
        for i in range(1, N + 1):
            fact = fact * i
        return fact
    else:
        return "Give positive number"

#---------------------------------------------------#

def max_value(a,b,c):
    if a>b and a>c:
     return a
    elif b>a and b>c:
     return b
    elif c>a and c>b:
     return c

#---------------------------------------------------#

def sum_natural(N):
 sum=0
 if N> 0:
  for i in range(1,N+1):
   sum=i+sum
  return sum

#---------------------------------------------------#

# count_digits in numbers
def count_digits(number):
    count = 0
    while number > 0:
        number = number // 10
        count += 1
    return count

#---------------------------------------------------#

#leap year

def leap_year(N):
   if (N % 4 == 0 and N % 100 != 0) or (N % 400 == 0):
      return leap_year
   else:
      return 'Not_leap_year'

#---------------------------------------------------#
#---------------------------------------------------#
#---------------------------------------------------#
#---------------------------------------------------#
#---------------------------------------------------#
#---------------------------------------------------#
#---------------------------------------------------#
#---------------------------------------------------#
#---------------------------------------------------#



  