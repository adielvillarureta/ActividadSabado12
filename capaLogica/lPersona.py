from capaDatos.dPersona import DPersona

class LPersona:
    def __init__(self):
        self.dPersona = DPersona()

    def mostrarPersona (self):
        return self.dPersona.mostrarPersona()
    
    def insertarPersona(self,persona:dict):
        return self.dPersona.insertarPersona(persona)