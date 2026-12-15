from oracle46eliminarenfermo import ConexionOracleEnfermos
print("Update apellido enfermo")
inscripcion = int(input("Introduzca inscripción de enfermo: "))
apellido = input("Nuevo apellido del enfermo: ")
conexion = ConexionOracleEnfermos()
respuesta = conexion.updateApellidoEnfermo(inscripcion, apellido)
print(f"Enfermos modificados: {respuesta}")
print("Fin de programa")