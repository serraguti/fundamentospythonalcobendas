#importamos la clase persona
#Normalmente, cuando son clases de utiliza 
#la sintaxis from
from models.persona import Persona
print("Programa de personas")
#Debemos crear una persona
person = Persona("Alumno", "Python", 1996, "Suiza")
person1 = Persona("Otra", "Persona", 1850, "Francia")
person2 = Persona("Alumn 2", "Python 2", 1950, "España")
lista = [person, person1, person2]
for p in lista:
    print(p)
print("---------------------")
#Accedemos a sus propiedades
person.nombre = "Alumno"
person.apellidos = "Python"
person.pais = "España"
person.anyoNacimiento = 1999
print(person.getNombreCompleto("un valor"))
print(f"Pais: {person.pais}, Año nacimiento: {person.anyoNacimiento}")
print(f"Edad: {person.getEdad()}")
print("Fin de programa")