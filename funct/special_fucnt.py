b=lambda x,y,z:x+y+z
print(b(3,4,5))



def check(num):
    if num%2==0:
        return 'even'
    else :
        return 'odd'

ans=check(21)
print(ans)






#filter 
l1=[76,55,32,1,23,4,7,9,10,11]

odd= filter(lambda x:x%2==1,l1)
print(list(odd))











