import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
cursor = connection.cursor()
#Comenzamos pidiendo los datos necesarios
iddoctor = int(input("Id del doctor: "))
apellido = input("Apellido: ")
especialidad = input("Especialidad: ")
salario = int(input("Salario: "))
sql = "select HOSPITAL_COD, NOMBRE from hospital"
cursor.execute(sql)
for id, nombre in cursor: 
    print(f"{id} - {nombre}")
print("Indique un código de hospital")
idhospital = int(input())
cursor.close()
cursor = connection.cursor()
sql = "insert into DOCTOR values (:idhospital, :id, :ape, :espe, :sal)"
cursor.execute(sql, (idhospital, iddoctor, apellido, especialidad, salario,))
registros = cursor.rowcount
connection.commit()
cursor.close()
connection.close()
print("Fin de programa")
