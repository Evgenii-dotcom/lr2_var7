class BankAccount:
    
    def __init__(self, account_holder, initial_balance=0):
        self.account_holder = account_holder
        self._balance = initial_balance  
        self._transaction_history = []  
    
    def deposit(self, amount):        
        if amount > 0:
            self._balance += amount
            self._transaction_history.append(f"Пополнение: +{amount} руб.")
            print(f"Счёт пополнен на {amount} руб. Баланс: {self._balance} руб.")
        else:
            print("Сумма пополнения должна быть положительной")
    
    def withdraw(self, amount):
        if amount > 0:
            if amount <= self._balance:
                self._balance -= amount
                self._transaction_history.append(f"Снятие: -{amount} руб.")
                print(f"Со счёта снято {amount} руб. Баланс: {self._balance} руб.")
            else:
                print("Недостаточно средств на счёте")
        else:
            print("Сумма снятия должна быть положительной")
    
    def get_balance(self):
        return self._balance
    
    def get_transaction_history(self):
        return self._transaction_history
    
    def __str__(self):
        return f"Владелец счёта: {self.account_holder}, Баланс: {self._balance} руб."


account = BankAccount("Иван Петров", 1000)
print(account)

account.deposit(500)
account.withdraw(200)
account.withdraw(2000)  

print("История операций:", account.get_transaction_history())