# #nexted tuple# 
# tuple1=(wamiq,4,hi,(87,50,88))
# print(tuple1[3][2])

# #reversing
# tuple1=(35,67,12,34,90)
# print(tuple1[ ::-1])

#typecasting tuple into list

# tuple1=(35,67,34,90)
# tuple2=list(tuple1)
# tuple2[3]=999
# print(tuple2)
# print(tuple(tuple2))


# text='python'
# a=tuple(text)
# print(a)
# print(''.join(a))





# tuple1=1,2,3,3,9,7,5,8,1,6,3,5,8,7,4,4,2,6,3,4,5,'wamiq','adnan','rasiq','imroz','adnan','wamiq','ikhlaaq'
# # print(tuple1[0:3])

# # print(tuple1[0:3:2])
# # new=tuple1[0::2]
# # print(new,tuple1)
# print(tuple1.count('wamiq'))
# print(tuple1.index('cyaan'))

tuple1='wamiq','adnan','hamza','imzroz','ikhlaaq','tauseef'
name1,*name2=tuple1
print(name2)
    
