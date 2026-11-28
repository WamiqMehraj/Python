# #nested if 
# #task: create a login password using nested if 


# email=input('enter your email-id: ')
# if email=="admin@123":
#     password=input('Enter your password: ')
#     if password=='wamiq@123':
#         print('You have successfully logged in...')
#     else:
#         print('Password incorrect, try again....')
# else:
#     print('Email invalid, try again.....')


#task make to make 2 step authentication  syst

# email=input('Enter your registered email id: ')
# password=input('Enter your password: ')
# if email=='admin@123'and password=='wamiq@123':
#     otp=input('Enter otp sent to: ')
#     if otp=='1234':
#         print('You have successfully logged in.....')
#     else:
#         print('Incorrect otp, please try again....')
# else:
#     print('Incorrect email id or password , please try again....')


# #apply for drivers license using nested if
# age=int(input('Enter your age: '))
# if age>=18 and age<70:
#     lear_lic=input('Do you have learners license: ')
#     if lear_lic=='yes':
#         print('You are eligible to apply for drivers license')
#     else:
#         print('You are not eligible, please get a learners license first....')
# else:
#     print('You do not meet the age eligibility criteria ') 




#task1:find the largest number among 3 numbers uing nested if 

# print('=============Mini number comparison system================')
# num1=int(input('Enter firdt nunebr: '))
# num2=int(input('Enter second number: '))
# num3=int(input('Enter third number: '))
# if num1>num2:
#     if num1>num3:
#         print(num1,'is the largest number')
#     else:
#         print(num3,'is the largest number')    
# elif num2>num1:
#     if num2>num3:
#         print(num2,'is the largest number')
#     else:
#         print(num3,'is the largest number')




#task2:to check if a string is a palindroem or not using nested if 

# print('=============Mini Palindrome checking system================')
# word=input("Enter the world you would like to check: ")
# list(word)
# if word[::-1]==word:
#     print(f'The given word {word},is a palindrome')
# else:
#     print(f'The given word {word},is not a palindrome')

# # task3:to make a system using armstrong number
# number=int(input('Enter a number to check if its an armstrong number: '))
# check=str(number)
# if number==check[0]**check[0]+check[1]**check[1]+check[2]**check[2]:
#     print('This is an armstrong  number')
# else:
#     print('Its not an srmstrong number')



# task 3 armstrong number
print('==========Armstrong number checking system==========')
text=input('enter a number to check if its an armstrong number: ')
check=tuple(text)
r=int(check[0])**len(text)+int(check[1])**len(text)+int(check[2])**len(text)
if text==str(r):
    print(' This is an armstrong number')
else:
    print('This is not an armstrong number')