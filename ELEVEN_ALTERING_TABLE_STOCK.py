#altering table stock
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="root",database="project")
def fetching_stock():
    c=mycon.cursor()
    c.execute("select * from stock")
    data=c.fetchall()
    count=c.rowcount
    print("Total number of rows retrieved: ",count)
    for r in data:
        print("Med_ID:", r[0], " Medicine name:", r[1], " Quantity:", r[2], " Price:", r[3])
def adding_stock():
    q="alter table stock ADD COLUMN expiry_date DATE;"
    
