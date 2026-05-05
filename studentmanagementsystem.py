import json

FILE = "students.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_student():
    data = load_data()
    name = input("Enter name: ")
    roll = input("Enter roll number: ")
    data.append({"name": name, "roll": roll})
    save_data(data)
    print("Student added!")

add_student()