#métodos del programa
def sumarNumeros(texto_numero):
    suma = 0
    for i in range(len(texto_numero)):
        letra = texto_numero[i]
        numero = int(letra)
        suma += numero
    return suma

#Programa de ejecución
print("Programa sumar números listas")
textos = []
#version 1
# for i in range(1, 7):
#     contenido = input("Introduzca una serie de numeros: ")
#     textos.append(contenido)

#version 2
while (len(textos) < 6):
    contenido = input("Introduzca una serie de numeros: ")
    #preguntamos si el usuario ya ha introducido textos repetidos
    if (contenido in textos):
        print(f"{contenido} ya lo has escrito")
    else:
        textos.append(contenido)

for dato in textos:
    suma = sumarNumeros(dato)
    print(f"{dato}: {suma}")

print("Fin de programa")