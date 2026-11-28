num1=int(input('enter first number: '))
num2=int(input('enter second number: '))
print('''
Operations  available
1 +
2 -
3 *
4 /
5 //
6 %
''')
operation=input('enter any arthmetic operation from above: ')
if operation=='+':
    print(f"The answer of {num1}{operation}{num2}={num1+num2}")
elif operation=='-':
    print(f"The answer of {num1}{operation}{num2}={num1-num2}")
elif operation=='*':
    print(f"The answer of {num1}{operation}{num2}={num1*num2}")
elif operation=='/':
    print(f"The answer of {num1}{operation}{num2}={num1/num2}")
elif operation=='//':
    print(f"The answer of {num1}{operation}{num2}={num1//num2}")
elif operation=='%':
    print(f"The answer of {num1}{operation}{num2}={num1%num2}")
else:
    print('The given operation is not available')