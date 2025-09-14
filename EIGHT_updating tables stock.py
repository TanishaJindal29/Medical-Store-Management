#UPDATING DATA
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="root",
                              database="project")
def updating():
    s=input("Enter medicine name you wanted to update: ")
    a=int(input("Enter new quantity: "))
    b=int(input("Enter new price: "))
    q="update stock set quantity=%s,price=%s where medicine_name=%s"
    values=(a,b,s)
    c=mycon.cursor()
    c.execute(q,values)
    mycon.commit()
    print("STOCK TABLE UPDATED SUCCESSFULLY")
updating()




