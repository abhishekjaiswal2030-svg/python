import requests as r

# data=r.get('https://www.flipkart.com/')
# print(data)
# amza=r.get('https://www.amazon.in/')
# print(amza)
# flip_c=('https://www.flipkart.com/samsung-galaxy-s25-5g-snapdragon-silver-shadow-128-gb/p/itm957543a944c80?pid=MOBHQDMKYG8JCE4R&lid=LSTMOBHQDMKYG8JCE4RZTNP8N&hl_lid=&marketplace=FLIPKART&fm=eyJ3dHAiOiJyZWNvIiwicHJwdCI6ImhwIiwibWlkIjoicGVyc29uYWxpc2VkUmVjb21tZW5kYXRpb24vcDJwLXNhbWUifQ%3D%3D&ctx=eyJkZWxpdmVyZWRCeSI6IiIsImRpc3BsYXlQcmljZSI6IjU3OTk5In0%3D&pageUID=1797940468489')
# c=r.get(flip_c)
#  print(c.text)
#  s=b(c)
#  print(s)
from bs4 import BeautifulSoup
print('==============================')
html = "<h1>Hello</h1><p>Price: ₹500</p>"
soup = BeautifulSoup(html)

print(soup.text)
print('==============================')

