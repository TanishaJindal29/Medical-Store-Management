#INSERTING INTO ORDERS TABLE
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="root",
                              database="project")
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
orders()
