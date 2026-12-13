import mysql.connector

con = mysql.connector.Connect(
    host="localhost",
    username="root",
    password="root",
    database="batch1342"
)

if con.is_connected():
    print("Database is connected..!!")
else:
    print("Database is not connected..!")

cur = con.cursor()
query = "insert into student(id,name,city,marks) values (%s,%s,%s,%s)"
data=(3,"Rahul","Mumbai",85)
cur.execute(query,data)
con.commit()
print("Data Inserted successfully..!!")
cur.close()
con.close()