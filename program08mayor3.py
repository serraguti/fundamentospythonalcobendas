print("Mayor 3 numeros")
print("Numero 1: ")
num1 = int(input())
print("Numero 2: ")
num2 = int(input())
print("Numero 3: ")
num3 = int(input())
suma = num1 + num2 + num3
media = suma / 3
mayor = 0
if (num1 > num2 and num1 > num3):
    mayor = num1
elif (num2 > num1 and num2 > num3):
    mayor = num2
else:
    mayor = num3
print(f"Mayor: {mayor}")
print(f"Suma: {suma}")
print(f"Media: {media}")
print("Fin de programa")

