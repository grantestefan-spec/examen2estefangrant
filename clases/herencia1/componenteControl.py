class ComponenteControl(object):
    
    def __init__(self, nombre, identificador, señalEntrada, estado):
        self.nombre = nombre
        self.identificador = identificador
        self.señalEntrada = señalEntrada
        self.estado = estado
    def __str__(self):
        return ("Componente: " + " " + self.nombre + " " + " ID: " + " " + self.identificador + " " + " Señal: " + " "  + self.señalEntrada + " " + " Estado: " + " " + self.estado)
    
    def activar(self):
        print("Componente activado")
    
    def desactivar(self):
        print("Componente desactivado")
    
    def mostrarInformacion(self):
        print(self)