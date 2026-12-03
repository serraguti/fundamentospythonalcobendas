from models.mes import Mes

print("Program Clases Meses")
tupla_meses = ("ENERO", "FEBRERO", "MARZO", "ABRIL")
lista_meses = []

for elem in tupla_meses:
    maximo = int(input(f"Temperatura máxima {elem}: "))
    minimo = int(input(f"Temperatura mínima {elem}: "))
    #Creamos un nuevo objeto mes
    mes = Mes()
    mes.nombre = elem
    mes.maxima = maximo
    mes.minima = minimo
    lista_meses.append(mes)
print("-------Datos almacenados-------")
for mes in lista_meses:
    print(f"{mes.nombre}: Max: {mes.maxima}, Min: {mes.minima}, Avg: {mes.getMediaMensual()}")
print("Fin de programa")
