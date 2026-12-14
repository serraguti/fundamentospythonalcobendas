import oracledb
print("Buscador empleados departamento")
connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")
cursor = connection.cursor()
iddept = int(input("Id del departamento: "))
sql = "select * from EMP where DEPT_NO=:param1"
cursor.execute(sql, (iddept,))
for row in cursor:
    print(f"Apellido: {row[1]} - Oficio: {row[2]} - Salario {row[5]}")
cursor.close()
connection.close()
print("Fin de programa")