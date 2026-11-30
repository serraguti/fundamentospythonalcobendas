print("Validación de DNI")
dni = input("Introduzca su DNI: ")
numeros_dni = dni[0:8]
letra_dni = dni[8:9]
resultado = int(numeros_dni) % 23
valores = "TRWAGMYFPDXBNJZSQVHLCKET"
letra_resultado = valores[resultado]
#comprobamos la letra del DNI con la letra del resultado
if (letra_resultado != letra_dni):
    print(f"La letra del dni es incorrecta: {letra_resultado}")
else:
    print(f"La letra del dni es correcta: {letra_dni}")
print("Fin de programa")