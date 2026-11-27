import pandas as pd

FILE = "staff_pandas.csv"
COLS = ["emp_id", "name", "dept", "salary"]


def read_df():
    try:
        return pd.read_csv(FILE)
    except FileNotFoundError:
        return pd.DataFrame(columns=COLS)


def write_df(df):
    df.to_csv(FILE, index=False)


def add_record():
    df = read_df()
    emp_id = int(input("ID: "))
    name = input("Name: ")
    dept = input("Dept: ")
    salary = float(input("Salary: "))

    df.loc[len(df)] = [emp_id, name, dept, salary]
    write_df(df)
    print("Added.")


def show_records():
    df = read_df()
    if len(df) == 0:
        print("No data.")
    else:
        print(df)


def edit_record():
    df = read_df()
    emp_id = int(input("ID to edit: "))

    if emp_id not in df["emp_id"].values:
        print("Not found.")
        return

    name = input("New Name: ")
    dept = input("New Dept: ")
    salary = float(input("New Salary: "))

    df.loc[df["emp_id"] == emp_id, ["name", "dept", "salary"]] = [name, dept, salary]
    write_df(df)
    print("Updated.")


def remove_record():
    df = read_df()
    emp_id = int(input("ID to remove: "))

    if emp_id not in df["emp_id"].values:
        print("Not found.")
        return

    df = df[df["emp_id"] != emp_id]
    write_df(df)
    print("Removed.")


while True:
    print("\n1. Add\n2. Show\n3. Edit\n4. Remove\n5. Exit")
    ch = input("Choice: ")

    if ch == "1":
        add_record()
    elif ch == "2":
        show_records()
    elif ch == "3":
        edit_record()
    elif ch == "4":
        remove_record()
    elif ch == "5":
        break
    else:
        print("Invalid choice.")
