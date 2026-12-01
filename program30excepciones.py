def controlErrores():
    try:
        numero = int(input("Introduzca un numero: "))
        print(f"Su número es: {numero}")
        numero2 = int(input("Dame un divisor: "))
        division = numero / numero2
        print(f"Division: {division}")
    except:
        print("Houston, tenemos un problema")
    finally:
        print("Esto es el final, con error o sin él")
    
#Programa de ejecución
print("Control de excepciones")
controlErrores()
print("Fin de programa")