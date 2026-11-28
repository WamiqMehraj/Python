# for i in range(1,10):
#     if i==5:
#         print(i)
#         break



#break
# i=1
# while i>0:
#     if i==5:
#         print(i)
#         break
#     i+=1



#continue
# l1=['ikhlaaq','wamiq','adil','adnan','imroz']
# for i in l1:
#     if i=='adil':
#         continue
#     print(i)

#pass
# for i in l1:
#     if i.startswith('a'):
#         print(i)
#     else:
#         pass



#using while to itrate list
# l1=[0,1,2,3,4]
# i=0
# while i<5:
#     print(l1[i])
#     i+=1

    
# #using while to itrate list in reverse
# l1=[0,1,2,3,4]
# i=4
# while i>-1:
#     print(l1[i])
#     i-=1
 

l1=[90,84,67,52]
c
for i in l1:





dict1={
    
    'ds':
    {'Wamiq':[20,2006],
    'ikhlaaq':[26,2000]
    },
    'cybersecuierty':
    {'Adnan':[21,"sgr",2005],
    'tauseef':[21,'sgr',2005],
    'asif':[22,'sgr',2004]
    }
}

keys=list(dict1.keys())
k=0
while k<len(keys):
    key=keys[k]
    value=dict1[key]
    print(f"{key} : {value}")
    k+=1
