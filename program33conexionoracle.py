#lo primero es importar nuestra libreria de oracle
import oracledb
#tenemos un objeto connection que nos pedirá el user, 
#password y servidor/bbdd
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
print("Conectados a Oracle!!!")
sql = "select * from DEPT"
#Creamos un cursor para ejecutar la consulta
cursor = connection.cursor()
#ejecutamos la consulta
cursor.execute(sql)
# #Almacenamos los datos en una fila
row = cursor.fetchone()
# #dibujamos la primera fila
print(row)
row = cursor.fetchone()
#dibujamos la segunda fila
print(row)
# #Almacenamos los datos en una fila
row = cursor.fetchone()
# #dibujamos la primera fila
print(row)
row = cursor.fetchone()
#dibujamos la segunda fila
print(row)
row = cursor.fetchone()
#dibujamos la segunda fila
print(row)
#como norma, debemos liberar las conexiones sobre la base 
#de datos cuando hemos terminado.
cursor.close()
connection.close()
print("Fin de programa")

