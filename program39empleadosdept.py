import oracledb
print("Buscador empleados departamento")
connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")
cursor = connection.cursor()
iddept = input("Id del departamento: ")
sql = f"select * from EMP where DEPT_NO={iddept}"
cursor.execute(sql)
for row in cursor:
    print(f"Apellido: {row[1]} - Oficio: {row[2]} - Salario {row[5]}")
cursor.close()
connection.close()
print("Fin de programa")