import requests
from bs4 import BeautifulSoup
import mysql.connector

db=mysql.connector.connect(
host="localhost",
user="root",
password="root",
database="testdb"
)

cursor=db.cursor()

page=requests.get("https://news.ycombinator.com")

soup=BeautifulSoup(page.text,"html.parser")

titles=soup.find_all("span",class_="titleline")

for t in titles:
    cursor.execute(
    "INSERT INTO news(title) VALUES(%s)",
    (t.text,)
    )

db.commit()