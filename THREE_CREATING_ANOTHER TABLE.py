#CREATING ANOTHER TABLE
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="root",database="project")
if mycon.is_connected():
    print("Succesfully connected to mysql database")
c=mycon.cursor()

c.execute("create table orders(Order_id  int,quantity int,Med_name varchar(20),Bill int)")
print("Table created successfully")

