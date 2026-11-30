#el import debe ser lo primero de nuestra app program
#import libreria24calculadora
from libreria24calculadora import multiplicar, sumarNumeros, restarNumeros, mostrarMenu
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
