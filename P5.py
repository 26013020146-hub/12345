class BankAccount:
	def __init__(self, owner, balance):
		self.owner = owner
		self.__balance = balance  # Private attribute

	def deposit(self, amount):
		if amount > 0:
			self.__balance += amount

	def withdraw(self, amount):
		if 0 < amount <= self.__balance:
			self.__balance -= amount
		else:
			print("Invalid or insufficient funds")

	def get_balance(self):
		return self.__balance


acc = BankAccount("Meera", 5000)
acc.deposit(1500)
acc.withdraw(7000)
print("Balance:", acc.get_balance())

try:
	print(acc.__balance)
except AttributeError as e:
	print("Error:", e)