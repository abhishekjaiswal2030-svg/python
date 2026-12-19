# student_info={'name':'ajeet','roll':101,'course':'DADS'}

# print(student_info['name']) # replce by last
# print(student_info.keys())  
# print(student_info.values())
# #class-object-function 
# teacher={'name':'Abhishek','batch_no':305,'time':'4:30-6:00'}
# print(teacher['name'])
# print(teacher.keys())
# print(teacher.values())
# student_infomation=[{'name':'ajeet','roll':101,'course':'DADS'},{'name':'abhi','roll':102,'course':'DADS'},{'name':'shafi','roll':103,'course':'DADS'},{'name':'jatin','roll':104,'course':'DADS'}]
# print(student_infomation[2]['roll'])
# print(student_infomation[2].keys())
# print(student_infomation[2].values()) 

# a='abhishekjaiswal20301@gmail.com'
# print(a.split('@')[0].strip(''))

# print(max(student_infomation,key='roll'.get))
# continue
# a={1,2,3,4,5,6,7,8,9,0}
# n=3
# s=set()
# for i in a:
#     if i==n:
#         continue
#     s.add(i)
# print(s)

def add_numbers(*args):
    total = sum(args)
    print("Total:", total)

# mostli use for tuple and list, set
add_numbers(10, 20)              # Output: Total: 30
add_numbers(10, 20, 30, 40)      # Output: Total: 100
add_numbers(5, 10, 15, 20, 25)   # Output: Total: 75