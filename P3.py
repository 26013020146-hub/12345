# Creating a list
nums = [12, 45, 7, 89, 34]
print("Original List:", nums)
# 1. Finding largest and second largest numbers
s = sorted(nums, reverse=True)
print("Largest number:", s[0])
print("Second largest number:", s[1])
# 2. Calculating sum and average
total = sum(nums)
average = total / len(nums)
print("Sum:", total)
print("Average:", average)
# 3. Removing duplicate elements
data = [1, 2, 2, 3, 4, 3, 5]
unique = []
for x in data:
	if x not in unique:
		unique.append(x)
print("Original List with duplicates:", data)
print("List after removing duplicates:", unique)
print("End of List Operations")