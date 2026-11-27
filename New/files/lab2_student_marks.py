# Aim: Python program using if-else, for loop and user-defined functions

def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return average


name = input("Enter student name: ")
marks = []

for i in range(3):
    mark = int(input(f"Enter marks for subject {i + 1}: "))
    marks.append(mark)

total = sum(marks)
average = calculate_average(marks)

print("\nStudent Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)

# Passing condition: minimum 40 marks in each subject
if marks[0] >= 40 and marks[1] >= 40 and marks[2] >= 40:
    print("Result: PASS")
else:
    print("Result: FAIL")
