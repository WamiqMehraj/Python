# def countdown(n):
#     if n==0:
#         return ''
#     print(n)
#     countdown(n-1)



# def ct(n):
#     if n==0:
#         return ''
#     elif n%2==0:
#         print(n)
    
#     ct(n-1)
# ct(100)



# def table(n,i):
#     if i==11:
#         return ''
#     print(n,'x',i,'=',n*i)
#     table(n,i+1)
# table(5,1)


#prime number detction

status=True 
num=int(input('enter a number to check if its prime or not: ')) 
i=2
while i<int(num/2):
    if num%i==0:
        status=False
        break
    i+=1
if status==True:
    print('The number is prime')
else:
    print('The number is not prime')
