# Aim: Python program to create, access, update and manipulate dictionaries

student = {
    "name": "Rahul",
    "age": 19,
    "course": "B.Tech CSE"
}
print("Original Dictionary:", student)

# Accessing using keys(), values(), items()
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

# get() method
print("Course:", student.get("course"))
print("Marks:", student.get("marks", "Not Found"))

# update() method
student.update({"marks": 85})
print("After update:", student)

# pop() method
student.pop("age")
print("After pop:", student)
