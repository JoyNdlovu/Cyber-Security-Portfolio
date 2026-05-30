import sqlite3

# Connect database file.
connection = sqlite3.connect("database_manip.db")

# Creating  a cursor — this sends SQL commands tools.
cursor = connection.cursor()

# Create table
# Define the three columns: id (integer), name (text), grade (integer)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS python_programming (
        id INTEGER,
        name TEXT,
        grade INTEGER
    )
""")

# Enter the 5 student rows.
# Use ? as placeholders for safety.
students = [
    (55, "Carl Davis", 61),
    (66, "Dennis Fredrickson", 88),
    (77, "Jane Richards", 78),
    (12, "Peyton Sawyer", 45),
    (2,  "Lucas Brooke", 99)
]

cursor.executemany("INSERT INTO python_programming VALUES (?, ?, ?)", students)

print("Students with grades between 60 and 80:")
cursor.execute("SELECT * FROM python_programming WHERE grade BETWEEN 60 AND 80")
results = cursor.fetchall()
for row in results:
    print(row)

# Changing Carl Davis's grade to 65
cursor.execute("""
    UPDATE python_programming
    SET grade = 65
    WHERE name = 'Carl Davis'
""")

# Delete Dennis Fredrickson's row.
cursor.execute("""
    DELETE FROM python_programming
    WHERE name = 'Dennis Fredrickson'
""")

# Change grade to 80 for all students with id > 55
cursor.execute("""
    UPDATE python_programming
    SET grade = 80
    WHERE id > 55
""")

# Save all changes to the database.
connection.commit()

# Close the connection cleanly.
connection.close()

print("All tasks completed successfully!")