import mysql.connector

mycon = mysql.connector.connect(host="localhost", user="root", passwd="root")
c = mycon.cursor()
c.execute("CREATE DATABASE project")
print("Database created successfully")
