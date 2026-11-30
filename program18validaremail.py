print("Validar Email")
email = input("Introduzca su email: ")
# •	Que el email tenga una @
if (email.find("@") == -1):
    print("No existe @ en el mail")
# •	Que el email tenga un punto
elif (email.count(".") == 0):
    print("No existe punto en el mail")
# •	@ ni al inicio ni al final
elif (email.startswith("@") or email.endswith("@")):
    print("El email no puede comenzar ni finalizar con @")
# •	Punto ni al inicio ni al final
elif (email.find(".") == 0 or email.endswith(".")):
    print("No puede haber punto al inicio o al final")
# •	Que el email solamente tenga una @
elif (email.count("@") > 1):
    print("El email solamente pude contener una @")
# •	Que exista un punto después de la @
elif (email.find("@") > email.rfind(".")):
    print("Debe existir un punto despues de @")
# •	El dominio de 2 a 4 caracteres
else:
    # paco.garcia@gmail.org
    #recuperamos la posicion del ultimo punto
    ultimo_punto = email.rfind(".")
    #recuperamos el dominio
    dominio = email[ultimo_punto + 1:]
    # la longitud del dominio
    longitud = len(dominio)
    if (longitud >= 2 and longitud <= 4):
        print("Email correcto")
    else:
        print("El dominio debe ser de 2 a 4 caracteres")
print("Fin de programa")
