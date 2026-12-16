import oracledb

class ConexionOracleEmpleados:
    def __init__(self):
        self.connection = oracledb.connect(user="system", password="oracle"
            ,dsn="localhost/xe")
    
    def modificarSalarioEmpleado(self, idempleado, salario):
        sql = "update EMP set SALARIO=:salario where EMP_NO=:id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (salario, idempleado, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def eliminarEmpleado(self, idempleado):
        sql = "delete from EMP where EMP_NO=:id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (idempleado, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def updateSalarioDepartamentos(self, iddepartamento, incremento):
        sql = "update EMP set SALARIO = SALARIO + :inc where DEPT_NO=:iddept"
        cursor = self.connection.cursor()
        cursor.execute(sql, (incremento, iddepartamento, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros