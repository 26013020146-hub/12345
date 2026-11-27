#use CSV
import csv 

#Write data into CSV (Marks of students)

with open("Studentmarks.csv", "w", newline="") as file:
    wr = csv.writer(file)
    wr.writerow(["Name", "Marks"])
    wr.writerow(["YO", "99"])
    wr.writerow(["B", "80"])
    wr.writerow(["ro", "90"])


#Read data using csv.reade()

print("\nRead with csv.reader()")
with open("Studentmarks.csv", "r") as file:
    r = csv.reader(file)
    for row in r:
        print(row)


#Read data using csv.DictReader()

print("\nRead with csv.DictReader()")
with open("Studentmarks.csv", "r") as file:
    r = csv.DictReader(file)
    for row in r:
        print(row)


#Calculate and display average

total = 0
count = 0

with open("Studentmarks.csv", "r") as file:
    r = csv.DictReader(file)
    for row in r:
        total =+ int(row["Marks"])
        count =+ 1

average = total/count

print("\nAveerage =", average)
