from clases.herencia1.taxi import Taxi
from clases.herencia1.auto_particular import AutoParticular

def main():
#def __init__(self, matricula, modelo, potenciaCV,numeroLicencia):
    coche = Taxi("123-GTO","Versa",1000,"123-a")
    print()
    print("**********")
    print(coche)
    coche.encender()
    coche.subirPasajeros()
    coche.acelerar()
    coche.frenar()
    coche.cobrarCuota()
    #crear el objeto de la clase
    #def __init__(self, clave, nombre, edad,marca,color,placa)
    ap = AutoParticular("123","Mony",15,"volvo","plata","987-G")#Pasar los valores como parámetro
    #imprimir el objeto
    print(ap)
    #Llamar a los métodos funcionales
    ap.subirseAuto()
    ap.arrancarAuto()
    ap.llegarDestino()
    ap.bajandoAuto()

if __name__ == "__main__":
    main()
    