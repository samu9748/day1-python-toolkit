import csv

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Age", "Course"])
    writer.writerow(["Rahul", 22, "Python"])
    writer.writerow(["Amit", 23, "Django"])
    writer.writerow(["Priya", 21, "Full Stack"])

print("CSV file created successfully!")

print("\nReading CSV Data:")

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)