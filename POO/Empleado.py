from datetime import datetime

class Empleado:
    def __init__(self, nombre, apellido1, apellido2=""):
        # Características
        self.nombre = nombre
        self.apellido1 = apellido1
        self.apellido2 = apellido2
        # Estados
        self.trabajando = False
        self.ubicacion = "Rentería"
        self.fichajes_entrada = []
        self.fichajes_salida = []
        self.sueldo_hora = 20
        self.dietas = 0

    # Los métodos son funciones con "self"
    def presentarse(self):
        print(
            f'Hola, mi nombre es {self.nombre} {self.apellido1} {self.apellido2}')

    def ficha(self):
        print("Biip, Biiiiip")
        self.dietas += 1
        self.trabajando = not self.trabajando
        if self.trabajando:
            self.fichajes_entrada.append(datetime.now())
        else:
            self.fichajes_salida.append(datetime.now())

    def viaja(self, nueva_ubicacion):
        print(f"{self.ubicacion} -----> {nueva_ubicacion}")
        self.ubicacion = nueva_ubicacion

    def calcula_tiempo_trabajado(self):
        if not self.fichajes_entrada or not self.fichajes_salida: return 0
        tiempo_total = 0
        for entrada, salida in zip(self.fichajes_entrada, self.fichajes_salida):
            tiempo_total = tiempo_total + (salida - entrada).total_seconds()
        return tiempo_total
    
    def asigna_sueldo(self):
        self.sueldo_hora += float(input("Cuánto quieres variar el sueldo"))
        print(f"Se ha asignado a {self.nombre} {self.apellido1} {self.sueldo_hora}€/h")

    def calcula_sueldo(self):
        horas_trabajadas = self.calcula_tiempo_trabajado() / 3600
        return horas_trabajadas * self.sueldo_hora + self.dietas


"""   
print(__name__)
if __name__ == "__main__":
    director = Directivo('Juan', 'Pérez', 'López')
    secretario = Oficinista('Juanito', 'Pérez', 'García')
    soldador = Peon("Luis", "Gómez")

    secretario.ficha()
    print(secretario.calcula_tiempo_trabajado())
    secretario.dietas

    print(secretario.calcula_sueldo())
    secretario.asigna_sueldo()
"""