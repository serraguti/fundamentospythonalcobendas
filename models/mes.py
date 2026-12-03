class Mes:
    def __init__(self):
        self.nombre = ""
        self.maxima = 0
        self.minima = 0
    
    def getMediaMensual(self):
        return (self.maxima + self.minima) / 2
