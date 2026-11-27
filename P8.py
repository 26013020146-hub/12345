# Create a list of student marks
marks = [
	[85, 78, 92],
	[70, 88, 75],
	[90, 95, 89],
	[65, 72, 80],
]
names = ["Asha", "Ravi", "Meera", "Kiran"]
# Calculate total and average marks
total = [sum(student_marks) for student_marks in marks]
average = [student_total / len(student_marks)
		   for student_total, student_marks in zip(total, marks)]
# Find highest and lowest marks
highest = max(max(student_marks) for student_marks in marks)
lowest = min(min(student_marks) for student_marks in marks)
# Display student performance
print("STUDENT PERFORMANCE ANALYSIS")
print("Name  Maths  Physics  Chemistry  Total  Average")
for name, student_marks, student_total, student_average in zip(
	names, marks, total, average
):
	print(
		f"{name:<6}{student_marks[0]:<7}{student_marks[1]:<9}"
		f"{student_marks[2]:<11}{student_total:<7}{student_average:.2f}"
	)
print("\nHighest Marks:", highest)
print("Lowest Marks:", lowest)