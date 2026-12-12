class student:
    def __init__(self,roll_no,name,course,semster,year,math,english,computer,physics,hindi):
        self.roll_no=roll_no
        self.name=name 
        self.course=course
        self.semster=semster 
        self.year=year
        self.math=math
        self.english=english
        self.computer=computer
        self.physics=physics
        self.hindi=hindi
    def s_roll_number(self):
        print('Roll Number: ',self.roll_no)
    def s_name(self):
        print('Student Name: ',self.name.title())
    def s_course(self):
        print('Course: ',self.course.upper())
    def s_semster(self):
        print('Semster: ',self.semster)
    def s_year(self):
        print('Year: ',self.year)
    def s_math(self):
        print('Math Marks:',self.math)
    def s_english(self):
        print('English Marks:',self.english)
    def s_computer(self):
        print('Computer Marks:',self.computer)
    def s_physics(self):
            print('Physics Marks:',self.computer)
    def s_hindi(self):
        print('Hindi Marks:',self.hindi)
    def s_total_marks(self):
        self.total=self.math+self.computer+self.english+self.hindi+self.physics
        print('Total Marks:',self.total)
        return self.total
    def s_pct(self):
        self.pct=(self.total/500)*100
        print('Percentage:',self.pct)
        return self.pct
    def s_pass_fail(self):
        if self.english >=33 and self.math>=33 and self.computer>=33 and self.physics>=33 and self.hindi>=33:
            print("----PASS----")
            return True
        else:
            print('----FAIL---')
            return False
    def s_grade(self):
        if self.s_pass_fail():
            if self.pct>=100 :
                print('Grade A')
            elif self.pct>=90:
                print('Grade B')
            elif self.pct>=70:
                print('Grade C')
            else:
                print('Grade D')
        else:
            print('----FAIL---')
    def Report_Card(self):
        self.s_roll_number()
        self.s_name()
        self.s_course()
        self.s_semster()
        self.s_year()
        self.s_math()
        self.s_english()
        self.s_computer()
        self.s_physics()
        self.s_hindi()
        self.s_total_marks()
        self.s_pct()
        self.s_pass_fail()
        self.s_grade()
    def all_reports(student):
        print("----All Id----")
        for s in student:
            s.Report_Card()
            print('*'*30)

student_1=student(101,"abhishek","b.com",6,2026,90,70,74,50,80)
student_1.s_roll_number()
# student_1.s_course()
# student_1.s_computer()
# student_1.s_total_marks()
# student_1.s_pct()
# student_1.s_grade()
# student_1.s_pass_fail()
# student_1.Report_Card()

# student_data=[student(101,"Abhishek","B.com",6,2026,90,70,74,50,80),student(102,"Divanshu","b.a.",6,2026,90,95,85,70,80),student(103,"Himanshu","b.a",6,2026,60,70,74,80,88)]
# student.all_reports(student_data)
# # student.all_reports(student_data)
# # student_data_1=[student(104,"saurabh","M.ba.",6,2026,59,78,94,70,80),student(105,"akash","b.a",6,2026,30,55,25,20,20),student(103,"shikha","b.a",6,2026,80,85,64,90,98)]
# # student.all_reports(student_data_1)