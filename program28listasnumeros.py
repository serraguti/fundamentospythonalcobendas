print("Practica lista de numeros")
numeros = []
#vamos a poner al usuario dentro de un bucle while
num = int(input("Dame un número: "))
while (num != 0):
    #guardamos el numero en la lista
    numeros.append(num)
    print(f"Tienes {len(numeros)} números guardados")
    num = int(input("Dame un número: "))

#En este código es cuando tendremos todos los números en la lista
#Mostramos todos los datos
for elem in numeros:
    print(f"- {elem}")
#ordenamos los números
numeros.sort()
menor = numeros[0]
mayor = numeros[len(numeros) - 1]
print(f"Número mayor: {mayor}")
print(f"Número menor: {menor}")
print("Fin de program")