# Get student name
name = input("Enter student name: ")
total = 0
result = "Pass"
# Get marks in three subjects
for i in range(1, 4):
	marks = int(input(f"Enter marks in subject {i}: "))
	total += marks
	if marks < 40:
		result = "Fail"
# Calculate average using function
def calculate_average(total):
	return total / 3
average = calculate_average(total)
# Check pass or fail
if total >= 120 and result != "Fail":
	result = "Pass"
else:
	result = "Fail"
# Display results
print("\nStudent Name:", name)
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Result:", result)