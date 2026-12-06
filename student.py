import sqlite3
db =sqlite3.connect("student.db")
db.execute("""CREATE TABLE IF NOT EXISTS student (id INTEGER PRIMARY KEY, name TEXT, marks INTEGER)""")
name=input("Name: ")
marks=int(input("Marks: "))
db.execute("insert INto student (name, marks) VALUES (?, ?)", (name, marks))
db.commit()
for row in db.execute("SELECT * FROM student"):
    print(row)
search=input("Search name: ")
for row in db.execute("SELECT * FROM student WHERE name = ?", (search,)):
    print("Found:", row)
print("Database ready")
db.close()

