#inheritence in oops
class A:
    def funct1(self):
        print('this is funtion 1 ')

    def funct2(self):
        print('this is function2')


class B:
    def funct3(self):
        print('this is function3')

class c(A,B):
    def funct4(self):
        print('this is function4')

obj1=c()
obj1.funct2()
obj1.funct1()
obj1.funct3()
obj1.funct4()