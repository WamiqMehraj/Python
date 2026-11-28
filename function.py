# def wamiq():
#     details=['Age=20','adress=Sgr']
#     print(details)
# def tauseef():
#     details=['Age=22','adress=Sgr']
#     print(details)
# def adnan():
#     details=['Age=21','adress=Sgr']
#     print(details)
# def asif():
#     details=['Age=22','adress=Sgr']
#     print(details)

# def addition():
#     num1=5
#     num2=7
#     print(num1+num2)


# #nested  fucntion
# def printPyramid():
#     for i in range (1,11):
#         for j in range(1,11-i):
#             print(' ',end='')
#         for k in range(1,i*2):
#             print('*',end='')
#         print()






# def numberFactorial():
#     num=int(input('enter a number: '))
#     fact=1
#     for i in range(1,num+1):
#         fact*=i 
#     print(fact)



        


# def summationEven():
#     print('Summation of first 100  even numbers')
#     sum=0
#     for i in range(1,101):
#         if i%2==0:
#             sum+=i
#     print(sum)



# #task1
# def makefactorial():
#     fact=1
#     for i in range(1,10):
#         fact*=i
#     print(fact)




# #task2
# def palindromechecking():
#     word=input('enetr a word to check if its a palindrome or not: ')
#     if word==word[::-1]:
#         print('The given word',word,'is a palindrome')
#     else:
#         print('The given word',word,'is not a palindrome')








# #task4
# def diamond1():
#     for i in range(1,21):
#         for j in range(1,11-i):
#             if i >12:
#                 break
#             else:
#                 print(' ',end='')
            
#         for k in range(1,i*2):
#             if i>12:
#                 print("*",end='')
#             else:
#                 pass
#     print()




def diamond2():
    i=1 
    while i<11:
        j=1
        while j<11-i:
            print(' ',end='')
            j=j+1    
        k=1
        while k<i*2:
            print('*',end='')
            k=k+1
        print()
        i=i+1
    i=0
    while i<11:
        b=1
        while b<i:
            print(' ',end='')
            b=b+1
        a=1
        while a<11-i*2:
            print('*',end='')
            a=a+1
        print()
        i=i+1
 



diamond2()