
# Creating a BanckAcount class

class BanckAcount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = int(balance)

    def deposit(self, amount):
        self.__balance += int(amount)
        print(f"Updated Balence = {self.__balance}")

    def Withdrawn(self, amount):
        if amount > self.__balance:
            print("Are you Mad !?")
        else:
            self.__balance -= int(amount)
            print(f"Updated Balence = {self.__balance}")

    def current_balence(self):
        return self.__balance


a123 = BanckAcount("Ram", 342)
a123.deposit(2300)
a123.Withdrawn(560)
print("updated current balace", a123.current_balence())
