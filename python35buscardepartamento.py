import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
data = input("Introduzca un Id de departamento")
cursor = connection.cursor()
sql = f"select * from DEPT where DEPT_NO={data}"
cursor.execute(sql)
#Como estamos buscando por PK, solamente nos 
#puede devolver una fila (fetchone())
row = cursor.fetchone()
#preguntamos si tenemos datos
if (not row):
    print(f"no existe el departamento {data}")
else:
    print(f"Nombre: {row[1]}, Localidad: {row[2]}")
cursor.close()
connection.close()
print("Fin de programa")
