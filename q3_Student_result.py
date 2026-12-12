# Q3. Student Result Management

# Ek Student class banao.

# Requirements:
# - Student name aur 5 subjects ke marks lo.
# - calculate_total() method banao.
# - calculate_percentage() method banao.
# - grade() method banao.
# - 90% se above A grade, 75% se above B grade, 60% se above C grade, otherwise D grade.

class Student():
    def __init__(self):
        
     self.Student_name =input("Enter your name :")
     self.mark= [int(input("Enter enlish mark :")),int(input("Enter math mark :")),int(input("Enter hindi mark :")),int(input("Enter science mark :")),int(input("Enter sst mark :"))]
     print('---------------')
    def calculate_total(self):
        total = sum(self.mark)
        return total

    def calculate_percentage(self):
        percentage= self.calculate_total() / 5
        return percentage

    def grade(self):
       if self.calculate_percentage()>  90 and self.calculate_percentage()<100:
         return ("A Grade")
       elif self.calculate_percentage() > 75:
         return ("B Grade")
       elif self.calculate_percentage() >60:
         return ("C Grade")
       elif self.calculate_percentage() >50 and self.calculate_percentage()() <= 35:
         return ("D Grade")
       else:
          return ("sorry bachha you are fail ")
d1 = Student()
print("total mark",d1.calculate_total())
print("total percentage",d1.calculate_percentage())
print("Total Grade",d1.grade())