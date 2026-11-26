print("Ejemplo libreria math")
#sintaxis con from
from math import pow, atan, hypot
num1 = 20
num2 = 4
potencia = pow(num1, num2)
tangente = atan(num1)
cosa = hypot(num2)
print(f"Potencia {num1} y {num2} = {potencia}")
print(f"Tangente: {num1} = {tangente}")
print(f"Hiponenusa {num2}: {cosa}")
print("Fin de programa")