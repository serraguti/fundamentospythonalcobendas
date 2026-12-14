import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
cursor = connection.cursor()
data = input("Introduzca inscripción para eliminar enfermo: ")
sql = f"delete from ENFERMO where INSCRIPCION={data}"
cursor.execute(sql)
#Lo unico que cambia es que no recorremos filas
#recuperamos cuantos registros han sido afectados
registros = cursor.rowcount
print(f"Registros eliminados: {registros}")
#despues de eliminar, hacemos los cambios permanentes
connection.commit()
#el cursor se cierra para reutilizarlo
cursor.close()
#a continuación queremos mostrar los enfermos.
sql = "select * from ENFERMO"
#recuperamos otro cursor en la misma variable
cursor = connection.cursor()
#ejecutamos la nueva consulta
cursor.execute(sql)
for enfermo in cursor:
    print(f"Inscripcion: {enfermo[0]}, Apellido: {enfermo[1]}")
cursor.close()
connection.close()
print("Fin de programa")