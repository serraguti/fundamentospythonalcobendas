#tendremos una serie de métodos ya creados 
#y que vamos a adaptar
def comprobarDni(dni):
    numeros_dni = dni[0:8]
    letra_dni = dni[8:9]
    resultado = int(numeros_dni) % 23
    valores = "TRWAGMYFPDXBNJZSQVHLCKET"
    letra_resultado = valores[resultado]
    #comprobamos la letra del DNI con la letra del resultado
    if (letra_resultado != letra_dni):
        return False
    else:
        return True

def getLetraDni(numero_dni):
    resultado = numero_dni % 23
    valores = "TRWAGMYFPDXBNJZSQVHLCKET"
    letra_resultado = valores[resultado]
    return letra_resultado

def validarEmail(email):
    if (email.find("@") == -1):
        return False
    elif (email.count(".") == 0):
        return False
    elif (email.startswith("@") or email.endswith("@")):
        return False
    elif (email.find(".") == 0 or email.endswith(".")):
        return False
    elif (email.count("@") > 1):
        return False
    elif (email.find("@") > email.rfind(".")):
        return False
    else:
        ultimo_punto = email.rfind(".")
        dominio = email[ultimo_punto + 1:]
        longitud = len(dominio)
        if (longitud >= 2 and longitud <= 4):
            return True
        else:
            return False