#referencia de la clase
from clases.herencia2.persona import Persona

class AutoParticular(Persona):
    def __init__(self, clave, nombre, edad,marca,color,placa):
        super().__init__(clave, nombre, edad)
        #Inicializando las propiedades de la clase
        self.marca = marca
        self.color = color
        self.placa = placa 
    #método str
    def __str__(self):
        return super().__str__()+" "+self.marca+" "+self.color+" "+self.placa
    
          
    #Métodos funcionales
    def subirseAuto(self):
        print("Subiendo al auto")
        
    def arrancarAuto(self):
        print("Encendiendo el radio")
        print("Arrancando el auto")
        
    def llegarDestino(self):
        print("Llegando al destino")
        
    def bajandoAuto(self):
        print("Bajando del auto")