try :
    list1=[6,7,33,55,0,22]
    print(f'the index number of 55 is {list1[6]} ')
except Exception as e:
    print('i got the error:',e)

#name error 
try:
    print(age)
except Exception as e:
    print(e)


#key error
0
try:
    dict1={
        'std1':'wamiq',
        'std2':'adnan',
        'std3':'asif'
    }
    print('the student namer for std1 is' ,dict1['std4'])

except Exception as e :
    print(f'The key {e} is not define')