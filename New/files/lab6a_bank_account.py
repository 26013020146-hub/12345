# Aim: Python program to create a BankAccount class demonstrating
# object creation, constructors, deposit/withdrawal and encapsulation

class BankAccount:
    def __init__(self, name, balance):
        self.name = name           # public attribute
        self.__balance = balance   # private attribute

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited {amount}. New balance: {self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print(f"Withdrawn {amount}. New balance: {self.__balance}")

    def get_balance(self):
        return self.__balance


account = BankAccount("Rahul", 1000)
account.deposit(500)
account.withdraw(300)
print("Final Balance:", account.get_balance())
