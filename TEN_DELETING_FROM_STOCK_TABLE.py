#deleting from stock table
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="root",database="project")
def fetching_stock():
    c=mycon.cursor()
    c.execute("select * from stock")
    data=c.fetchall()
    count=c.rowcount
    print("Total number of rows retrieved: ",count)
    for r in data:
        print("Medicine name is:",r[0]," Quantity is:",r[1]," Price is:",r[2])
fetching_stock()
def del_stock():
    c=mycon.cursor()
    c.execute("select * from stock")
    data=c.fetchall()
    a=input("Enter the name of the medicine you want to delete from stock table: ")
    for r in data:
        if r[0]==a:
            q="delete from stock where medicine_name= "+a
    #b="select * from stock"
            c=mycon.cursor()
            c.execute(q)
            #c.execute(b)
            mycon.commit()
            print("RECORD FROM STOCK TABLE DELETED SUCCESSFULLY")
del_stock()
print("---AFTER DELETION-----")
fetching_stock()
