#PYTHON PROJECT
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="root",database="project")

#INSERTING INTO STOCK
def stock():
    x="insert into stock(med_id,medicine_name,quantity,price) values(100,'Glucophage',21,10)"
    y="insert into stock(med_id,medicine_name,quantity,price) values(101,'Zocor',76,790)"
    z="insert into stock(med_id,medicine_name,quantity,price) values(102,'Zestril',32,3200)"
    c=mycon.cursor()
    c.execute(x)
    c.execute(y)
    c.execute(z)
    mycon.commit()
    print("RECORD INSERTED SUCCESSFULLY")

#INSERTING INTO ORDERS
def orders():
    x="insert into orders(Order_id,quantity,Med_name,Bill) values(109,03,'Glucophage',30)"
    y="insert into orders(Order_id,quantity,Med_name,Bill) values(102,01,'Zocor',790)"
    z="insert into orders(Order_id,quantity,Med_name,Bill) values(190,05,'Zestril',16000)"
    x1="insert into orders(Order_id,quantity,Med_name,Bill) values(321,10,'Ativan',4500)"
    x2="insert into orders(Order_id,quantity,Med_name,Bill) values(110,07,'Paracetamol',1610)"
    c=mycon.cursor()
    c.execute(x)
    c.execute(y)
    c.execute(z)
    c.execute(x1)
    c.execute(x2)
    mycon.commit()
    print("RECORD INSERTED SUCCESSFULLY")

#FETCHING FROM STOCK
def fetching_stock():
    c=mycon.cursor()
    c.execute("select * from stock")
    data=c.fetchall()
    count=c.rowcount
    print("Total number of rows retrieved: ",count)
    for r in data:
        print("Medicine id is:",r[0],"Medicine name is:",r[1],"Quantity is:",r[2],"Price is:",r[3])

#FETCHING FROM ORDERS
def fetching_orders():
    c=mycon.cursor()
    c.execute("select * from orders")
    data=c.fetchall()
    count=c.rowcount
    print("Total number of rows retrieved: ",count)
    for r in data:
        print("Order id is:",r[0]," Quantity is:",r[1]," Medicine name is: ",r[2],"Bill is: ",r[3])

#UPDATING STOCK TABLE
def updating_stock():
    while True:
        print("--------------MENU-------------")
        print("1.Press 1 to insert new stock data")
        print("2.Press 2 to update the existing stock")
        print("3.Press 3 to delete")
        choice=int(input("Enter your choice: "))
        if choice==1:
            z=int(input("Enter medicine id: "))
            s=input("Enter medicine name: ")
            a=int(input("Enter quantity: "))
            b=int(input("Enter new price: "))
            x="insert into stock(med_id,medicine_name,quantity,price) "+(z,s,a,b)
            c.execute(x)
            mycon.commit()
            print("RECORD INSERTED SUCCESSFULLY")
        elif choice==2:
            s=input("Enter medicine name you wanted to update: ")
            a=int(input("Enter new quantity: "))
            b=int(input("Enter new price: "))
            q="update stock set quantity=%s,price=%s where medicine_name=%s"
            values=(a,b,s)
            c=mycon.cursor()
            c.execute(q,values)
            mycon.commit()
            print("STOCK TABLE UPDATED SUCCESSFULLY")
        elif choice==3:
            fetching_stock()
            a=input("Enter stock id you want to delete: ")
            q="delete from stock where med_id= "+a
            c=mycon.cursor()
            c.execute(q)
            mycon.commit()
            print("STOCK DELETED SUCCESSFULLY")
        else:
            print("OOPS!INVALID CHOICE")
            break

#DELETING FROM ORDERS
def del_orders():
    fetching_orders()
    a=input("Enter order id you want to deleted: ")
    q="delete from orders where Order_id= "+a
    c=mycon.cursor()
    c.execute(q)
    mycon.commit()
    print("ORDER DELETED SUCCESSFULLY")

#DELETING FROM STOCK
def del_stock():
    fetching_stock()
    a=input("Enter stock id you want to delete: ")
    q="delete from stock where med_id= "+a
    c=mycon.cursor()
    c.execute(q)
    mycon.commit()
    print("STOCK DELETED SUCCESSFULLY")

while True:
    print("----------------MENU---------------")
    print("1.Press 1 to show the stock table")
    print("2.Press 2 to show the orders table")
    print("3.Press 3 to update the stock table(insert/modify/delete)")
    print("4.Press 4 to delete a record from orders table")
    choice=int(input("Enter your choice: "))
    if choice==1:
        fetching_stock()
    elif choice==2:
        fetching_orders()
    elif choice==3:
        updating_stock()
    elif choice==4:
        del_orders()
    else:
        print("CHOICE DOESN'T MATCH!YOU ARE EXITED FROM THE PROGRAM")
        break


    


        
    


    
    
    






