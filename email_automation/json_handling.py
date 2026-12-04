import json

student = {
    "name": "Rahul",
    "age": 22,
    "course": "Python Full Stack"
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("JSON file created successfully!")

print("\nReading JSON Data:")

with open("student.json", "r") as file:
    data = json.load(file)

print(data)

print("Student Name:", data["name"])
print("Student Age:", data["age"])
print("Student Course:", data["course"])