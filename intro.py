import os
from getpass import getpass
import mysql.connector 
from mysql.connector import Error

connection = None

try:
    connection = mysql.connector.connect(
        host= "localhost",
        user= "root",
        password= "mysql",
        database= "employee_database",
        port= 3306,
        use_pure= True
    )

    print("DB Connection SUCCESS !")

    # this is an object like resultset in java
    cursor = connection.cursor() 
    cursor.execute("SELECT * FROM employee")

    employees = cursor.fetchall()

    for employee in employees:
        print(employee)

    cursor.close()    

except Error as e:
    print("DB ERROR !", e)

finally:
    if connection is not None and connection.is_connected():
        connection.close()