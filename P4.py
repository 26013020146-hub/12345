# 1. Dictionary to store subject marks
marks = {
"Maths": 85,
"Physics": 78,
"Chemistry": 92
}
print("--- Subject Marks ---")
print("Marks:", marks)
# 2. Dictionary methods
# keys()
print("\nDictionary Keys:", marks.keys())
# values()
print("Dictionary Values:", marks.values())
# items()
print("Dictionary Items:", marks.items())
# get()
print("Maths Marks:", marks.get("Maths"))
print("Biology Marks:", marks.get("Biology", 0))
# 3. Calculating total and average
total = sum(marks.values())
average = total / len(marks)
print("\nTotal Marks:", total)
print("Average Marks:", average)
# Finding subject with highest marks
topper = max(marks, key=marks.get)
print("Topper Subject:", topper)
# 4. update() method
marks.update({"Biology": 88})
print("\nAfter Adding Biology:", marks)
# 5. pop() method
removed = marks.pop("Physics")
print("Removed Physics Marks:", removed)
print("After Removing Physics:", marks)
# 6. setdefault() method
marks.setdefault("English", 80)
print("After setdefault():", marks)
# 7. copy() method
new_marks = marks.copy()
print("Copied Dictionary:", new_marks)
# 8. Student records using dictionary
students = {
101: {"name": "Asha", "marks": 85},
102: {"name": "Rahul", "marks": 55},
103: {"name": "Priya", "marks": 92},
104: {"name": "Kiran", "marks": 68}
}
print("\n--- Student Records ---")
# Display all student records using items()
for roll, details in students.items():
	print("Roll No:", roll,
		  "Name:", details["name"],
		  "Marks:", details["marks"])
# Display students scoring 60 or more
print("\nStudents Scoring 60 or More:")
for roll, details in students.items():
	if details["marks"] >= 60:
		print(roll, details["name"], details["marks"])
# 9. Adding a new student using update()
students.update({
105: {"name": "Anu", "marks": 75}
})
print("\nAfter Adding New Student:", students)
# 10. Removing a student using pop()
students.pop(102)
print("\nAfter Removing Roll No. 102:", students)
print("\nEnd of Experiment 5")