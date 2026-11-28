# l1=[1,2,3,4,[6,7,8]]
# l2=l1.copy()
# l2[4].append(11)
# print(l2)
# print(l1)

#deepcopy

# import copy
# l1=[1,2,3,4,[6,7,8]]
# l2=copy.deepcopy(l1)
# l2.append(99)
# print(l2)
# print(l1)


#nested loops
# for i in range(1,4):
#     print('student:',i)
#     for j in range(1,6):
#         print('Notes:',j,end=' ')


#to prijnt horizontally
# for i in range(1,11):
#     print(i,end=',')


#task
# for i in range(1,11):
#     for j in range(1,11):
#         print('*',end='')
#     print()
  

#task


# n=1
# for i in range(1,8):
#     for j in range(i):
#         print('*',end='')
#     print()


#making a  astric pyramid 
rows =int(input('Enter the number of rows you want :'))
for i in range(1,rows):
    for j in range(1,rows-i):
        print(' ',end='')
    for k in range(i*2-1):
        print('*',end='')
    print()



#task :diamond of starts
