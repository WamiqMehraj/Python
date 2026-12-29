#this balance is accessible by all and can be maanipulated


# class balance:
#     def __init__(self,balance):
#         self.balance=balance
# obj1=balance(50000)
# print(obj1.balance)
# obj1.balance=100
# print(obj1.balance)


# #encapsulation

class balance:
    def __init__(self,balance):
        self.__balance=balance


#but not how will the actual user see his balance

    def check_balance(self):
        print('Your bank balance is',self.__balance)

obj1=balance(50000)
obj1.__balance=50
obj1.check_balance()
print(obj1.__balance)


# class bank:
#     def __init__(self,name,adress,mobile,acc_number,balance):
#         self._name=name#PUBLIC DETAISL CAN BE ACCESSERD AND MANIPULATED by anyone 
#         self._adress=adress
#         self._mobile=mobile
#         self.__acc_number=acc_number #private details whicvh cannot be displayed until the specific function is called
#         self.__balance=balance
#     def private_details(self):
#         print(f'Your acc.number is: {self.__acc_number}, your Balance is: {self.__balance}')

# ciyaan=bank('Ciyaan','Up',12345667,"47525373",'$0.22')
# # print(ciyaan._name,ciyaan._adress,ciyaan._mobile,)

# # ciyaan.private_details()  
# ciyaan.__acc_number='123'
# print(ciyaan.__acc_number)
# ciyaan.__balance='$2'
# print(ciyaan.__balance)





# #task1 to add code for tpin in banking system
# class BankAccount:

#     def __init__(self, name, balance):
#         self.name = name
#         self.__balance = balance
#         # self.__tpin=tpin
#         # self.__entered_tpin=input('enter your tpin: ')
#     # def deposit(self, amount):

#     #     if self.__tpin==self.__entered_tpin:
#     #         if amount > 0:
#     #             self.__balance += amount
#     #             print("Amount deposited successfully!")
#     #         else:
#     #             print("Invalid deposit amount!")
#     #     else:
#     #         print('incorrect tpin,please try agian...')

#     # def withdraw(self, amount):

#     #     if self.__tpin==self.__entered_tpin:
#     #         if amount > 0 and amount <= self.__balance:
#     #             self.__balance -= amount
#     #             print("Withdrawal successful!")
#     #         else:
#     #             print("Insufficient balance or invalid amount!")
#     #     else:
#     #         print('Incorrect tpin,please try again...')
 
#     # def check_balance(self):
#     #     print("Current Balance:", self.__balance)


# account1 = BankAccount("Ayaan", 50000)

# # account1.check_balance()

# # account1.deposit(10000)

# # account1.withdraw(15000)

# # account1.check_balance()
# account1.__balance=500

# print(account1.__balance)
