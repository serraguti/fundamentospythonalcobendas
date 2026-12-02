class Persona:
    #constructor de una clase
    def __init__(self, nombre, ape, anyo, pais):
        #Aqui declaramos las propiedades
        self.nombre = nombre
        self.apellidos = ape
        self.anyoNacimiento = anyo
        self.pais = pais
        self.__peso = 70
    
    def __str__(self):
        return f"{self.nombre}, Edad {self.getEdad()}"
    
    def __metodoPrivado(self):
        print("Método privado solo para Persona")
    
    #metodos de la clase persona
    def getNombreCompleto(self, descripcion):
        return self.nombre + " " + self.apellidos + " " + descripcion
    
    def getEdad(self):
        return 2026 - self.anyoNacimiento


