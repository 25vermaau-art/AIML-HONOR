import sqlite3

conn = sqlite3.connect("workers.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS workers (id INTEGER PRIMARY KEY, name TEXT, dept TEXT, salary REAL)")
conn.commit()


def add_worker():
    wid = int(input("ID: "))
    name = input("Name: ")
    dept = input("Dept: ")
    salary = float(input("Salary: "))

    cur.execute("INSERT INTO workers VALUES (?, ?, ?, ?)", (wid, name, dept, salary))
    conn.commit()
    print("Added.")


def view_workers():
    cur.execute("SELECT * FROM workers")
    rows = cur.fetchall()
    for r in rows:
        print(r)


def update_worker():
    wid = int(input("ID to update: "))
    name = input("New Name: ")
    dept = input("New Dept: ")
    salary = float(input("New Salary: "))

    cur.execute("UPDATE workers SET name = ?, dept = ?, salary = ? WHERE id = ?", (name, dept, salary, wid))
    conn.commit()
    print("Updated.")


def delete_worker():
    wid = int(input("ID to delete: "))

    cur.execute("DELETE FROM workers WHERE id = ?", (wid,))
    conn.commit()
    print("Deleted.")


while True:
    print("\n1. Add\n2. View\n3. Update\n4. Delete\n5. Exit")
    ch = input("Choice: ")

    if ch == "1":
        add_worker()
    elif ch == "2":
        view_workers()
    elif ch == "3":
        update_worker()
    elif ch == "4":
        delete_worker()
    elif ch == "5":
        conn.close()
        break
    else:
        print("Invalid choice.")
