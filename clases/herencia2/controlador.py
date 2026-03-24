from clases.herencia1.componenteControl import ComponenteControl

class Controlador(ComponenteControl):
    
    def __init__(self, nombre, identificador, señalEntrada, estado, tipoControl):
        super().__init__(nombre, identificador, señalEntrada, estado)
        self.tipoControl = tipoControl
    
    def __str__(self):
        return super().__str__() + " " + "Tipo de control: " + " " + self.tipoControl
    
    def procesarSeñal(self):
        print("El controlador está procesando la señal")