#dbms project
#CREATING TABLE AND SHOWING CONNECTIVITY
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="root",
                              database="project")
if mycon.is_connected():
    print("Succesfully connected to mysql database")
c=mycon.cursor()
# c.execute("DROP TABLE IF EXISTS stock")   # pehle purani table hata do
c.execute("CREATE TABLE stock (med_id INT PRIMARY KEY, medicine_name VARCHAR(20), quantity INT, price INT)")
print("Stock table created successfully")
