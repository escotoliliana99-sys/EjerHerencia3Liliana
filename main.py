#Referenciar a la clase
from clases.herencia1.taxi import Taxi
from clases.herencia1.auto_particular import Auto

def main():
    #Crear el objeto de la clase y pasar los valores como parámetro
    coche=Taxi("123-GTO","Versa",1000,"123-a")
    print(coche)
    coche.encender()
    coche.subirPasajeros()
    coche.acelerar()
    coche.frenar()
    coche.cobrarCuotas()
    coche1=Auto("124-GTO","Porsche",1000,"123-a")
    print(coche1)
    coche1.encender()
    coche1.pasear()
    coche1.acelerar()
    coche1.frenar()
    coche1.irAlSuper()
    
if __name__=='__main__':
    main() 