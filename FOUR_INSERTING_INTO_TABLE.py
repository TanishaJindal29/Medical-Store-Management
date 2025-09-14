#dbms project
#CREATING TABLE AND SHOWING CONNECTIVITY
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="root",database="project")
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
#INSERTING VALUES IN THE TABLE


    
stock()
