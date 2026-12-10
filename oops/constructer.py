class totalSalary:
    def __init__(self,name,dept,sal,bonus):
        self.name=name
        self.dept=dept
        self.sal=int(sal)
        self.bonus=int(bonus)
    def cal_total_salary(self):
        print(f'The total salary of {self.name} is {self.sal + self.bonus}')
    def display_details(self):
        print(f'''
name:{self.name}
Department:{self.dept}
''')

# imroz=totalSalary('Imroz','CR',50000,10000)
# imroz.cal_total_salary()
# imroz.display_details()






#task1
class percentage:
    def __init__(self,name='abc',adress='xyz',roll='yyy',*marks):
        self.marks=sum(marks)
        self.name=name
        self.adress=adress
        self.roll=roll
    def details(self):
        print(f'''
Name:{self.name}    
roll number:{self.roll}
adress:{self.adress}
''')
    def cal_total_makrs(self):
        print(f'The total marks are: {self.marks} out of 500')
 

ciyaan=percentage('ciyaan','UP','78383',70,60,70,55,45)

ciyaan.details()
ciyaan.cal_total_makrs()

