import sqlite3

connection = sqlite3.connect("bluestock_mf.db")

cursor = connection.cursor()

cursor.execute("""
    ALTER TABLE fact_aum
    ADD COLUMN aum_lakh_crore REAL
""")

cursor.execute("""
    ALTER TABLE fact_aum
    ADD COLUMN num_schemes INTEGER
""")

connection.commit()

print("fact_aum table updated successfully!")

cursor.execute("PRAGMA table_info(fact_aum)")

print("\nUpdated fact_aum columns:")
for column in cursor.fetchall():
    print(column[1])

connection.close()