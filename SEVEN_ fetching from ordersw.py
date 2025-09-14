#fetching orders table
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="root",database="project")
def fetching_orders():
    c=mycon.cursor()
    c.execute("select * from orders")
    data=c.fetchall()
    count=c.rowcount
    print("Total number of rows retrieved: ",count)
    for r in data:
        print("Order id is:",r[0]," Quantity is:",r[1]," Medicine name is: ",r[2],"Bill is:",r[3])

fetching_orders()
 
