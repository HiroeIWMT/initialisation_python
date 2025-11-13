import pymssql

SERVER = 'localhost'       # または 'localhost\\SQLEXPRESS'
USER = 'sa'
PWD = 'Pa$$w0rd'
BDD = 'DEMO_PYTHON'

cnx = pymssql.connect(SERVER, USER, PWD, BDD)

cursor = cnx.cursor()
cursor.execute('SELECT * FROM Clients WHERE nom=%s and code_postal=%s', ('Depp', '60601'))
for row in cursor:
    print(row)
    print(row[0])

cursor.execute("SELECT prenom, nom FROM Clients WHERE code_postal='60601'")
print(cursor.fetchone())

cursor.execute("SELECT prenom, nom FROM Clients WHERE code_postal like '9%'")
print(cursor.fetchall())

cursor.close()
cnx.close()

with pymssql.connect(SERVER, USER, PWD, BDD) as conn:
    with conn.cursor(as_dict=True) as cursor:
        cursor.execute('SELECT * FROM Clients WHERE nom=%s and code_postal=%s', ('Depp', '60601'))
        for row in cursor:
            print(row)

with pymssql.connect(SERVER, USER, PWD, BDD) as conn:
    with conn.cursor(as_dict=True) as cursor:
        cursor.execute(""" CREATE PROCEDURE FindPerson @name VARCHAR(100) 
        AS BEGIN SELECT * FROM Clients 
        WHERE nom like @name END """)
        cursor.callproc('FindPerson', ('D%',))
        for row in cursor:
            print(row)