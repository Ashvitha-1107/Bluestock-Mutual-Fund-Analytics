import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("bluestock_mf.db")

# Enable foreign key support
connection.execute("PRAGMA foreign_keys = ON")

# Read SQL schema file
with open("sql/schema.sql", "r") as file:
    schema = file.read()

# Execute table creation statements
connection.executescript(schema)

print("Database created successfully!")

# Display created tables
cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
""")

print("\nTables in database:")
for table in cursor.fetchall():
    print(table[0])

connection.close()