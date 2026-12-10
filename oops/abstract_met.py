from abc import ABC,abstractmethod
class ATM(ABC):
    @abstractmethod # will not allow to make an object until
    def withdraw(self):
        pass



class payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
    @abstractmethod
    def refund(self,amount):
        pass

class phonepe(payment):
    def pay(self,amount):
        print(f'The amount {amount} has been sucessfully paid')
    def refund(self,amount):
        print(f'The amount{amount} has been sucessfully refunded')
wamiq=phonepe()
wamiq.pay(3000)
wamiq.refund(2500)



class Develoer:
    @abstractmethod
    def dev(self,amount):
        pass
class user:
    @abstractmethod
    def user(self,amount):
        pass

class dis(Develoer,user):
    def dev(self,amount):
        self.amount=amount-amount/10
    def user(self,amount):
        self.amount=amount-amount/20
    
