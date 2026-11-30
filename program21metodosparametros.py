#declaramos los metodos
def saludar(nombre):
    print(f"Que tal estas hoy, {nombre}???")

def mostrarDatos(dia, mes):
    print(f"Hoy es {dia} de {mes}")

#Iniciamos nuestro programa
print("Ejemplo metodos parametros")
usuario = input("Dime tu nombre: ")
saludar(usuario)
mostrarDatos("lunes", "noviembre")
print("Fin de programa")