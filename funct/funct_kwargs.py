# def printdetails(**kwargs):
#     print(kwargs)
#     print(type(kwargs))


# printdetails()

#** means kwargs , kwargs key word isnt necessary 
# def printdetails(**a):
#     print(a)
#     print(type(a))

# printdetails(name='wamiq',age=20)


# def laptopdetails(color='unkown',price,company='unkown'):
#     print(color, price,company)


def productanme(**a):
    return 'The prodcts are:', list(a.keys()), list(a.values())
def summation(*b):
    return 'The total for all three prodcuts is: ',sum(int(a.values()))


products=productanme(jacket='599',coat='399',blanket='799')
price=prducts



