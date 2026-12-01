import mysql.connector

def create_database():
    db = mysql.connector.connect(
        host="server-demo.mysql.database.azure.com",
        user="ceryl",
        passwd="Test1234"
    )

    cursor = db.cursor()
    cursor.execute("CREATE DATABASE sample_db")

    db.close()

def create_table():
    db = mysql.connector.connect(
        host="server-demo.mysql.database.azure.com",
        user="ceryl",
        passwd="Test1234",
        database="sample_db"
    )

    cursor = db.cursor()

    cursor.execute("""
    CREATE TABLE employees (
        empid INT AUTO_INCREMENT PRIMARY KEY,
        empname VARCHAR(45),
        department VARCHAR(45),
        salary INT
    )
    """)

    db.close()

def insert_data():
    db = mysql.connector.connect(
        host="server-demo.mysql.database.azure.com",
        user="ceryl",
        passwd="Test1234",
        database="sample_db"
    )

    cursor = db.cursor()
    sql = "INSERT INTO employees (empname, department, salary) VALUES (%s, %s, %s)"
    values = ("Alice", "HR", 50000)

    cursor.execute(sql, values)
    db.commit()
    db.close()

def get_data():
    db = mysql.connector.connect(
        host="server-demo.mysql.database.azure.com",
        user="ceryl",
        passwd="Test1234",
        database="sample_db"
    )

    cursor = db.cursor()
    cursor.execute("SELECT * FROM employees")
    for row in cursor.fetchall():
        print(row)

    db.close()


#create_database()
#create_table()
insert_data()
get_data()