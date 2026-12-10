# class Dog:
#     def sound (self):
#         print('bark')
# class Cat:
#     def sound (self):
#         print('meow')
# class crow:
#     def sound(self):
#         print('crew')



# dog=Dog()
# cat=Cat()
# crow=crow()

# def accesssounds(access):
#     return access.sound()

# accesssounds(dog)
# accesssounds(cat)
# accesssounds(crow)



class credit:
    def maketransactions(self,amount):
        print(f'Transaction creditied with amount {amount}')
class debit:
    def maketransactions(sel,amount):
        print(f'The amount debited is {amount}')


credit=credit()
debit=debit()

    
def Transaction(t,a):
    t.maketransactions(a)

Transaction(credit,500)
Transaction(debit,400)


#METHODD OVERLOADING
# class total1:
#     def calcuate(self,*args):
#         return sum(args)
# class total2:
#     def calcuate(self,*args):
#         return sum(args)

# class total3:
#     def calculate(self,*args):
#         return sum(args)


# obj1=total1()
# print(obj1.calcuate(5,6,9,2,3))
# obj2=total2()
# print(obj2.calcuate(5,0,22,877,88,990))
# onj3=total3()
# print(obj2.calcuate(673,9845,98743))




#METHOD OVERWRITING 
class parent:
    def sound(self):
        print('Parent sound')
    
class child(parent):
    def sound(self):
        print('child sound')


obj1=child()
obj1.sound()



