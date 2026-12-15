#Traemos la clase de acceso a datos
from oracle46eliminarenfermo import ConexionOracleEnfermos

print("Probando clases de Oracle")
inscripcion = int(input("Inscripción del enfermo a eliminar: "))
#Debemos crear un objeto de Conexion
oracle = ConexionOracleEnfermos()
respuesta = oracle.eliminarEnfermo(inscripcion)
print(f"Enfermos eliminados: {respuesta}")
print("Fin de programa")