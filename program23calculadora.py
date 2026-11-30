#declaracion de metodos
def sumarNumeros(num1, num2):
    return num1 + num2

def restarNumeros(num1, num2):
    return num1 - num2

def multiplicar(num1, num2):
    return num1 * num2

def mostrarMenu():
    print("0.- Salir")
    print("1.- Sumar")
    print("2.- Restar")
    print("3.- Multiplicar")
    print("Seleccione una opción")

#Ejecucion del programa principal
print("Programa calculadora")
numero1 = int(input("Dame número 1: "))
numero2 = int(input("Dame número 2: "))
mostrarMenu()
opcion = int(input())
while (opcion != 0):
    res = 0
    if (opcion == 1):
        res = sumarNumeros(numero1, numero2)
    elif (opcion == 2):
        res = restarNumeros(numero1, numero2)
    elif (opcion == 3):
        res = multiplicar(numero1, numero2)
    print(f"El resultado es {res}")
    mostrarMenu()
    opcion = int(input())
print("Fin de programa")