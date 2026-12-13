import mysql.connector

class Student_info:
    con= mysql.connector.connect(
        host="localhost",
        username="root",
        password="root",
        database="batch1342"
    )
    
    def insertData(self):
        cur=self.con.cursor()
        cur.execute("insert into student(id,name,city,marks) values (%s,%s,%s,%s)", (4,"Neha","Nashik",73),)
        self.con.commit()
        print("Data Inserted..!!")
        cur.close()
        self.con.close()

    def deleteData(self):
        cur=self.con.cursor()
        cur.execute("delete from student where id = %s",(3,))
        self.con.commit()
        print("Data daleted..!!")
        cur.close()
        self.con.close()

    def updateData(self):
        cur=self.con.cursor()
        cur.execute("update student set name=%s,city =%s, marks=%s  where id = %s",('Anushka','Mumbai','78',4))
        self.con.commit()
        print("Data updated..!!")
        cur.close()
        self.con.close()

    def getAllData(self):
       cur=self.con.cursor()
       cur.execute("select * from student")
       record = cur.fetchall()
       for r in record:
          print(r)        
       cur.close()
       self.con.close()

    def getSingleData(self):
        cur =  self.con.cursor()
        cur.execute("select * from student where id = %s",(4,))
        data =  cur.fetchone()
        print(data)
        cur.close()
        self.con.close()

stud=Student_info()
stud.insertData()
stud.deleteData()
stud.updateData()
stud.getAllData()
stud.getSingleData()