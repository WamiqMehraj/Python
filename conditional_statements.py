# a=10
# b=100
# if a==b:
#     print('yes a and b are equal')
# else :
#  print('no a and b are not equal')


#password checking
password='wamiq@123'  #instead of creating a seperate variable compare the input password with a string containing the real password
user_input=input('enter your password ')
if  password==user_input:
  print('you have successfully logged in')
else:
  print("password incorrect, please try again ")
