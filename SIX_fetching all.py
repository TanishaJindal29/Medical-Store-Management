#dbms project
#CREATING TABLE AND SHOWING CONNECTIVITY
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="root",database="project")
#fetching data
def fetching():
    c=mycon.cursor()
    c.execute("select * from stock")
    data=c.fetchall()
    count=c.rowcount
    print("Total number of rows retrieved: ",count)
    for r in data:
        print("Medicine name is:",r[0]," Quantity is:",r[1]," Price is:",r[2])
fetching()
