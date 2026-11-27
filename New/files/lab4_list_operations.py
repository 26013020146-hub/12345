# Aim: Python program to perform various list operations

numbers = [12, 45, 2, 45, 67, 23, 12, 89, 89]
print("Original List:", numbers)

# Largest and second largest element
unique_sorted = sorted(set(numbers), reverse=True)
largest = unique_sorted[0]
second_largest = unique_sorted[1]
print("Largest Element:", largest)
print("Second Largest Element:", second_largest)

# Sum and average
total = sum(numbers)
average = total / len(numbers)
print("Sum:", total)
print("Average:", average)

# Removing duplicate elements
no_duplicates = list(set(numbers))
print("List after removing duplicates:", no_duplicates)
