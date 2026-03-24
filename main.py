from clases.herencia2.controlador import Controlador
from clases.herencia2.moduloSalida import ModuloSalida

def main():
    
    controlador = Controlador("Controlador PID","C001","4-20mA","Activo","PID")
    controlador.activar()
    controlador.procesarSeñal()
    print(controlador)
    
    modulo = ModuloSalida("Módulo de salida", "C002", "24V", "Activo", "Digital")
    modulo.activar()
    modulo.enviarSeñal()
    print(modulo)

if __name__ == '__main__':
    main()