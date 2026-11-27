# Aim: Python program to demonstrate multilevel inheritance
# (Student and Hostel Management scenario)

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"Person created: {name}, Age: {age}")


class Student(Person):
    def __init__(self, name, age, roll_no):
        #super().__init__(name, age)
        self.roll_no = roll_no
        print(f"Student Roll No: {roll_no}")


class HostelStudent(Student):
    def __init__(self, name, age, roll_no, room_no):
        super().__init__(name, age, roll_no)
        self.room_no = room_no
        print(f"Hostel Room No: {room_no}")

    def display(self):
        print("\n--- Student Details ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll No:", self.roll_no)
        print("Room No:", self.room_no)


s1 = HostelStudent("Anita", 18, "CSE101", "H-205")
s1.display()
