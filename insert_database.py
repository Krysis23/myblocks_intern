import mysql.connector

db = mysql.connector.connect(
host="localhost",
user="root",
password="root",
database="testdb"
)

cursor=db.cursor()

sql="INSERT INTO students(name,age) VALUES(%s,%s)"

cursor.execute(sql,("Parth",21))

db.commit()

print("Inserted")