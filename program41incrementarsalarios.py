import oracledb
print("Incremento de salario empleados")
connection = oracledb.connect(user="system",password="oracle", dsn="localhost/xe")
oficio = input("Introduzca un oficio: ")
incremento = int(input("Incremento salarial: "))
cursor = connection.cursor()
sql = "update EMP set SALARIO=SALARIO + :incremento where upper(OFICIO)=upper(:oficio)"
cursor.execute(sql, (incremento, oficio, ))
registros = cursor.rowcount
connection.commit()
cursor.close()
sql = "select * from EMP where upper(OFICIO)=upper(:oficio)"
cursor = connection.cursor()
cursor.execute(sql, (oficio, ))
for row in cursor:
    print(f"{row[1]} - {row[2]} - {row[5]}")
cursor.close()
connection.close()
print("Fin de programa")