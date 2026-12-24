import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("bluestock_mf.db")

# Read SQL queries
with open("sql/queries.sql", "r") as file:
    sql_script = file.read()

# Split and execute individual queries
queries = [
    query.strip()
    for query in sql_script.split(";")
    if query.strip()
]

cursor = connection.cursor()

for i, query in enumerate(queries, start=1):
    print(f"\n========== QUERY {i} RESULTS ==========")

    try:
        cursor.execute(query)
        results = cursor.fetchall()

        # Display column names
        columns = [description[0] for description in cursor.description]
        print(columns)

        for row in results[:10]:
            print(row)

        print(f"Total rows returned: {len(results)}")

    except Exception as error:
        print("Error:", error)

connection.close()