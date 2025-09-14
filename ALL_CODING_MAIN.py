#INSERTING VALUES IN THE TABLE
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="root",database="project")
c=mycon.cursor()
c.execute("create table `order`(Order_id int,Med_name varchar(20),Bill int)")

print("TABLE CREATED SUCCESSFULLY")
          

def stock():
    x="insert into stock(medicine_name,quantity,price) values('Glucophage',21,10)"
    y="insert into stock(medicine_name,quantity,price) values('Zocor',76,790)"
    z="insert into stock(medicine_name,quantity,price) values('Zestril',32,3200)"
    c=mycon.cursor()
    c.execute(x)
    c.execute(y)
    c.execute(z)
    mycon.commit()
    print("RECORD INSERTED SUCCESSFULLY")
    
stock()

# '''if mycon.is_connected():
#     print("Succesfully connected to mysql database")
# c=mycon.cursor()
# #c.execute("create table stock(medicine_name varchar(20),quantity int,price int)")
# #print("Table created successfully")


# stock()
        
#     #print("Record inserted successfully")
# b=("insert into stock(medicine_name,quantity,price) values('Amlodipine',10,200)")
# c=mycon.cursor()
# c.execute(a)
# c.execute(b)
# mycon.commit()
# print(c.rowcount,"RECORD INSERTED SUCCESSFULLY")
# data=c.fetchall()
# count=c.rowcount
# print("Total number of rows retrieved: ",count)
# for r in data:
#     print(r)'''

# '''if mycon.is_connected():
#     print("Succesfully connected to mysql database")
# c=mycon.cursor()

# c.execute("create table orders(Order_id  int,quantity int,Med_name varchar(20),Bill int)")
# print("Table created successfully")'''
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="admin",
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




    

