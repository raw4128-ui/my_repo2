from bank_account import BankAccount

account1=BankAccount("12345",10000)
print(account1)
account1.deposit(5000)
print(account1)

account2=BankAccount("12222",12000)
print(account2)
account2.withdraw(500)
print(account2)

print(account1.get_balance())
print(account2.get_balance())