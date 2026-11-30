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
# •	El dominio de 2 a 4 caracteres

