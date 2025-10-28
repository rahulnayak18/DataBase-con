import mysql.connector

con=mysql.connector.connect(
    host='localhost',
    user='root',
    password='Root',
    database='testdb'
    
    )

my_cursor=con.cursor() #It will give a access or a cursor to database

# my_cursor.execute('show databases') # if we want execute a query then we use execute()
my_cursor.execute('select * from employees')
# res=my_cursor.fetchall() # which is gives all employees data
res=my_cursor.fetchone()
for i in res:
    print(i)


try:

    con=mysql.connector.connect(
        host='localhost',
        user='root',
        password='Root',
        database='student'
    )

    mycon=con.connect()
    print(mycon)
    print("connection is open")

except Exception as e:
    print("somthing is worng")

finally:
    print("connecton is closed")

