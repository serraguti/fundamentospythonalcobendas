import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
print("Insertar departamento")
num = input("Id del departamento")
nom = input("Nombre: ")
loc = input("Localidad: ")
cursor = connection.cursor()
sql = f"insert into DEPT values ({num}, '{nom}', '{loc}')"
cursor.execute(sql)
registros = cursor.rowcount
connection.commit()
cursor.close()
print(f"Departamentos insertados: {registros}")
sql = "select * from DEPT"
cursor = connection.cursor()
cursor.execute(sql)
for numero, nombre, localidad in cursor:
    print(f"{numero} - {nombre} - {localidad}")
cursor.close()
connection.close()
print("Fin de programa")