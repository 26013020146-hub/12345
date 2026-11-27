
class Person:
    def __init__(self, name, gender, age):
        self.name = name
        self.gender = gender
        self.age = age

class Student(Person):
    def __init__(self, name, gender, age, prn):
        super().__init__(name, gender, age)
        self.prn = prn
        
class Hostel_student(Student):
    def __init__(self, name, gender, age, prn, room_no):
        super().__init__(name, gender, age, prn)
        self.room_no = room_no

    def display(self):
        print("Name:", self.name)
        print("Gender", self.gender)
        print("Age", self.age)  
        print("PRN", self.prn)  
        print("Room No.", self.room_no)

A123 = Hostel_student("Ram", "Male", 19, 38746, 645)
A123.display()

