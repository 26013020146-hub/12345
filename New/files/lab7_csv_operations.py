# Aim: Python program to write/read a CSV file and calculate average marks

import csv

# Writing to a CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Marks"])
    writer.writerow(["Amit", 78])
    writer.writerow(["Sneha", 85])
    writer.writerow(["Raj", 92])

# Reading using csv.reader()
print("Reading with csv.reader():")
with open("students.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# Reading using csv.DictReader() and calculating average marks
print("\nReading with csv.DictReader():")
total = 0
count = 0
with open("students.csv", "r") as file:
    dict_reader = csv.DictReader(file)
    for row in dict_reader:
        print(row)
        total += int(row["Marks"])
        count += 1

average = total / count
print("\nAverage Marks:", average)
