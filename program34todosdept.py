import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
cursor = connection.cursor()
sql = "select * from DEPT"
cursor.execute(sql)
for numero, nombre, localidad in cursor:
    print(f"Id: {numero}, nombre: {nombre}, localidad: {localidad}")

#Para recorrer un cursor se utilizan bucles for
for row in cursor:
    print(row)
    #podemos acceder a los datos de cada columna
    #de la fila de forma individual.
    #En oracle se realiza con el índice de la columna
    #de la consulta
    print(row[2]) #localidad
    #en otras bbdd si que se puede acceder por 
    #nombre de columna
    #nombre = row.DNOMBRE
cursor.close();
connection.close()
print("Fin de programa")