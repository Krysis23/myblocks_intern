import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="companydb"
)

cursor = conn.cursor()

query = """
SELECT
employees.name,
employees.age,
departments.department_name
FROM employees
JOIN departments
ON employees.department_id = departments.id
"""

cursor.execute(query)

rows = cursor.fetchall()

print("Employee List\n")

for row in rows:
    print(f"Name: {row[0]}")
    print(f"Age : {row[1]}")
    print(f"Department: {row[2]}")
    print("------------------------")

cursor.close()
conn.close()