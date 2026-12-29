# add=lambda a,b:(a+b)
# print(add(10,20))
# m=lambda a,b:(a-b)
# print(m(20,10))

# l=[1,2,3,4,8,7,218,5,50]
# # n=list(map(lambda a:a+20,l)
# # print(n)
# # g=list(map(lambda a:a+20,l)),list(filter(lambda b:(b>30),l))
# g = list(filter(lambda b: b > 30, map(lambda a: a + 20, l)))
# print(g)

# from selenium import webdriver

# d = webdriver.Chrome() 
# d.get("https://github.com/")

# print(d.title)
# headings = d.find_elements(By.TAG_NAME, "h2"))
# from selenium import webdriver
# from selenium.webdriver.common.by import By

# d = webdriver.Chrome()
# d.get("https://github.com/")

# # Example: find all <h2> heading elements
# headings = d.find_elements(By.TAG_NAME, "h2")
# print(len(headings))
# for h in headings[:5]:
#     print(h.text)

# d.quit()
# import requests

# resp = requests.get("https://github.com/", timeout=10)

# print(type(resp))         # <class 'requests.models.Response'>
# print(resp.status_code)   # e.g., 200
# print(resp.text[:500])    # First 500 chars of HTML (full page is huge)