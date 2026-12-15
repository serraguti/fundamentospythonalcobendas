import oracledb

class ConexionOracleEnfermos:
    #Creamos la conexion en el constructor
    def __init__(self):
        self.connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")
    
    #creamos un metodo para eliminar un enfermo y 
    #debe recibir la inscripcion
    def eliminarEnfermo(self, inscripcion):
        sql = "delete from ENFERMO where INSCRIPCION=:dato"
        cursor = self.connection.cursor()
        cursor.execute(sql, (inscripcion, ))
        self.connection.commit()
        registros = cursor.rowcount
        cursor.close()
        return registros
    
    def updateApellidoEnfermo(self, inscripcion, apellido):
        sql = f"update ENFERMO set apellido=:apellido where INSCRIPCION=:inscripcion"
        cursor = self.connection.cursor()
        cursor.execute(sql, (apellido, inscripcion, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros
        
