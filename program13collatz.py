print("Conjetura de Collatz")
numero = int(input("Introduzca número: "))
while (numero != 1):
    if (numero % 2 == 0):
        #par
        numero = int(numero / 2)
    else:
        #impar
        numero = numero * 3 + 1
    print(numero)
print("Fin de programa")