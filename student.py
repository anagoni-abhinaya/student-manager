import sqlite3
db = sqlite3.connect("student.db")
db.execute("""CREATE TABLE IF NOT EXISTS student (id INTEGER PRIMARY KEY, name TEXT, marks INTEGER)""")
db.commit()
while True:
    print("1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit")
    choice = input("choose: ")
    if choice == "1":
        name = input("Name: ")
        marks = int(input("Marks: "))
        db.execute("INSERT INTO student (name, marks) VALUES (?, ?)", (name, marks))
        db.commit()
    elif choice =="2":
        for row in db.execute("SELECT * FROM student"):
            print(row)
    elif choice == "3":
        search = input("Search name: ")
        for row in db.execute("SELECT * FROM student WHERE name = ?", (search,)):
            print("Found:", row)
    elif choice == "4":
        name = input("Name to update: ")
        marks = int(input("New marks: "))
        db.execute("UPDATE student SET marks = ? WHERE name = ?", (marks, name))
        db.commit()
        print("Updated")
    elif choice == "5":
        name = input("Name to delete: ")
        db.execute("DELETE FROM student WHERE name = ?", (name,))
        db.commit()
        print("Deleted")
    elif choice == "6":
         break
db.close()
