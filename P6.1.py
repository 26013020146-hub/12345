class Person:
	def __init__(self, name, age):
		self.name = name
		self.age = age

	def show(self):
		print("Name:", self.name, "| Age:", self.age)
class Student(Person): # Single inheritance
	def __init__(self, name, age, course):
		super().__init__(name, age)
		self.course = course

	def show(self):
		super().show()
		print("Course:", self.course)
class Hosteller(Student): # Multilevel inheritance
	def __init__(self, name, age, course, room):
		super().__init__(name, age, course)
		self.room = room

	def show(self):
		super().show()
		print("Room:", self.room)

h = Hosteller("Kiran", 18, "BCA", "B-12")
h.show()
print(isinstance(h, Person), issubclass(Student, Person))