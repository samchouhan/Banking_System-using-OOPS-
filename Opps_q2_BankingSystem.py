class Account:
    def __init__(self,bal,acc):#arguments#
        self.balance=bal#variables
        self.account_no=acc
#OBJECTS#
    #Functions#
    
    #debit method
    def debit(self,amount):
        self.balance-=amount
        print("Rs.",amount,"was debited form your account...")
        print("Total balance=",self.get_balance())
        
    def credit(self,amount):
        self.balance+=amount
        print("Rs.",amount,"was credited to your account...")  
        print("Total balance=",self.get_balance())
    def get_balance(self):
        return self.balance
            
acc1=Account(1000,12345)
print(acc1.balance)
print(acc1.account_no)

acc1.credit(50000)#salary
acc1.debit(15000)#Home expenses
