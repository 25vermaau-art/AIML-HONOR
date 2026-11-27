import csv

FILE_NAME = "staff.csv"
FIELDS = ["id", "name", "dept", "salary"]


def get_all():
    try:
        with open(FILE_NAME, "r") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def save_all(data):
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(data)


def add_staff():
    data = get_all()
    sid = input("ID: ")
    name = input("Name: ")
    dept = input("Dept: ")
    salary = input("Salary: ")
    data.append({"id": sid, "name": name, "dept": dept, "salary": salary})
    save_all(data)
    print("Added.")


def show_staff():
    data = get_all()
    if not data:
        print("No data.")
        return
    for item in data:
        print(item["id"], item["name"], item["dept"], item["salary"])


def edit_staff():
    data = get_all()
    sid = input("ID to edit: ")
    for item in data:
        if item["id"] == sid:
            item["name"] = input("New Name: ")
            item["dept"] = input("New Dept: ")
            item["salary"] = input("New Salary: ")
            save_all(data)
            print("Updated.")
            return
    print("Not found.")


def remove_staff():
    data = get_all()
    sid = input("ID to remove: ")
    new_data = [item for item in data if item["id"] != sid]
    if len(new_data) == len(data):
        print("Not found.")
    else:
        save_all(new_data)
        print("Removed.")


while True:
    print("\n1. Add\n2. Show\n3. Edit\n4. Remove\n5. Exit")
    ch = input("Choice: ")

    if ch == "1":
        add_staff()
    elif ch == "2":
        show_staff()
    elif ch == "3":
        edit_staff()
    elif ch == "4":
        remove_staff()
    elif ch == "5":
        break
    else:
        print("Wrong choice.")
