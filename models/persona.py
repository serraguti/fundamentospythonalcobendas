class Persona:
    #constructor de una clase
    def __init__(self, nombre, ape, anyo, pais):
        #Aqui declaramos las propiedades
        self.nombre = nombre
        self.apellidos = ape
        self.anyoNacimiento = anyo
        self.pais = pais
    
    #metodos de la clase persona
    def getNombreCompleto(self):
        return self.nombre + " " + self.apellidos
    
    def getEdad(self):
        return 2026 - self.anyoNacimiento


