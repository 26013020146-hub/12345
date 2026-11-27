import csv
# Write CSV
with open("students.csv", "w", newline="") as f:
	w = csv.writer(f)
	w.writerow(["Name", "Roll", "Marks"])
	w.writerow(["Asha", 101, 88])
	w.writerow(["Ravi", 102, 72])
	w.writerow(["Meera", 103, 95])
# Read CSV as lists
with open("students.csv", newline="") as f:
	for row in csv.reader(f):
		print(row)
# Read CSV as dictionaries and compute average
total = 0
count = 0
with open("students.csv", newline="") as f:
	for row in csv.DictReader(f):
		print(row["Name"], "scored", row["Marks"])
		total += int(row["Marks"])
		count += 1
print("Average marks:", round(total / count, 2))