# Aim: Python program using input(), print() and type conversion functions

name = input("Enter your name: ")
age = input("Enter your age: ")

age = int(age)            # type conversion: string to integer
future_age = age + 5

print("Name:", name)
print("Current Age:", age)
print("Age after 5 years:", future_age)
