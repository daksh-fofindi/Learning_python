#Create account class with two attributes-balance & account no.
#create methods for debit, credit & printing the balance
credit_m = 0
debit_m = 0

while True:
    account = input("Enter 8 digit account no. from database by employee : ")
    
    if len(account) == 8 :
        break
    else:
        print("Invalid account no. !")

balance = int(input("Enter the initial balance: "))


class Bank:
    def __init__(self, balance, account):
        self.balance = balance
        self.account = account
        
    
    def prt_balance(self):
        return self.balance
    
    def sum(self):
        self.balance += credit_m
        return self.balance
    
    def sub(self):
        if self.balance <= debit_m:
            print("Insufficient Balance!")
            return self.balance
        else:
            self.balance -= debit_m
            return self.balance
    
    
cus = Bank(balance, account)   

while True:
    bank_acc = input("Enter 8 digit account no. : ")
    
    if len(bank_acc) == 8 :
        break
    else:
        print("Invalid account no. !")


while True:
    if bank_acc == account:
        print("Enter the following keywords to check balance, debit money or credit money-")
        print("1. check balance:  blnc \n2. Credit money:  cdm \n3. Debit money:  dbm \n4. To exit:  exit")
        a = input("Enter the keyword: ")

        if a == "blnc" :
            print("The current balance is: ",cus.prt_balance(), "₹")
        elif a == "cdm" :
            credit_m = int(input("Enter the credit ammount: "))
            print("The current balance is: ", cus.sum(), "₹")
        elif a == "dbm":
            debit_m = int(input("Enter the debit ammount: "))
            print("The current balance is: ", cus.sub(), "₹")
        elif a == "exit":
            print("Thank you for Banking with us.")
            break
        else:
            print("Enter appropriate keyword!")
    else:
        print("Sorry account no. not matched!")
        break
