#Podemos dar un alias a nuestra librería para 
#todo el programa
import libreria25validaciones as validar
print("Programa validaciones")
dni = input("Introduce tu DNI: ")
respuesta = validar.comprobarDni(dni)
if (respuesta == True):
    print(f"El dni {dni} es correcto")
else:
    print(f"La letra del dni {dni} no se corresponde")
# numero_dni = int(input("Introduce tu numero de DNI: "))
# letra = validar.getLetraDni(numero_dni)
# print(f"La letra del numero {numero_dni} es {letra}")
# email = input("Introduce tu email: ")
# respuesta = validar.validarEmail(email)
# if (respuesta == True):
#     print("El email es correcto")
# else:
#     print("El email es incorrecto, algo has hecho mal...")
print("Fin de programa")
