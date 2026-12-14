import oracledb
connection = oracledb.connect(user="system",password="oracle", dsn="localhost/xe")
print("Conectados a Oracle")
data = input("Introduzca la inscripción de un enfermo: ")
sql = f"select * from ENFERMO where inscripcion={data}"
cursor = connection.cursor()
cursor.execute(sql)
row = cursor.fetchone()
if (row):
    print(f"Apellido: {row[1]}, Dirección: {row[2]}")
else:
    print(f"No existe el registro {data}")
cursor.close()
connection.close()
print("Fin de programa")