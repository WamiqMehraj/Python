# def summation(x,y): #
#     a=x
#     b=y
#     print(a+b)        #function definiton

# summation(10,20) #fuunction calling



def miniCalculator(a,b,op):
    x=a
    y=b
    if op=='+':
        print(x+y)
    elif op=="-":
        print(x-y)
    elif op=='*':
        print(x*y)
    else:
        print('Invalid symbol')

# num1=int(input('enter first number: '))
# num2=int(input('enter second number: '))
# print('Operations available:(+,-,*)')
# operation=input('Select operation: ')





def tm(*args):
    print(type(args))




# def square(number,y):
#     print('The square of',number,'is',number**y)
 

# number=int(input('eenter the numebr you want: '))
# y=int(input('Enter the power you want: '))
# square(number,y)




def wamiq(*args):
    x=args
    print(sum(x))
    

wamiq(10,20,30,40)

    