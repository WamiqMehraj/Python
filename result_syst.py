# jk_bose_result={21:[' Tauseef','maths:21',90,85,92,89,100]}
# roll_number=int(input("enter your roll number: "))
# print("your result is:", jk_bose_result[roll_number])


# # task1
# print("======================Welcome to Mini online order system===================")
# list1=['Shampoo','Soap','Toothpaste']
# print('Items available:',list1)
# print("Selected item:",list1[0])
# dict1={
# 'Shampoo': ['Id: 1337', 'Price:199','quantity: 1'],
# 'Soap': ['Id: 1338', 'Price:99' ,'Quantity: 1 '],
# 'Toothpaste': ['Id:1339', 'Price: 149', 'Quantity: 1']
# }
# product_name=(dict1['Shampoo'])
# print(product_name)
   


#task1 with input func
print("======================Welcome to Mini online order system===================")
list1=['Shampoo','Soap','Toothpaste']
print('Items available:',list1)
dict1={
list1[0]: ['Id: 1337', 'Price:199','quantity: 1'],
list1[1]: ['Id: 1338', 'Price:99' ,'Quantity: 1 '],
list1[2]: ['Id:1339', 'Price: 149', 'Quantity: 1']
}
selected_item=input("Please select an item from the list: ")
print('Your selected item is:',selected_item)
product_name=dict1[selected_item]
print("Product details:", product_name)



