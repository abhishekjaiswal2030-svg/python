import re as r

p = "I am best i want to play god of war Abhishekjaiswal2030@gmaill.com"
# print(r.findall("a[a-z]+[0-9]+@[a-z]+.[a-z]+", p))
# print(r.findall("[a-z.0-9.A-Z]+@", p))
# print(r.findall("[a-z.0-9.A-Z]+", p))
# print(r.findall("[a-z]+[0-9]+[A-Z]+@", p))
# print(r.findall("[a-z.0-9.A-Z.]+", p))
print(r.findall('[A-z.0-9]+@[a-z.a-z]+',p))
print(r.findall('[A-Z.a-z.0-9].+',p))
