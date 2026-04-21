from datetime import datetime

class Persona:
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
        self.sueldo_hora = 20       #20 es el sueldo mínimo
        self.dietas = 0

    # Los métodos son funciones con "self"
    def presentarse(self):
        print(
            f'Hola, mi nombre es {self.nombre} {self.apellido1} {self.apellido2}')
    @property
    if input("Escribe password: ") == "password":
            return self.__edad
        else:
            return "No te doy la información"
    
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
    
    def asignar_sueldo(self,nuevo_sueldo):
        self.sueldo_hora=nuevo_sueldo
        print(f"Se ha asignado a {self.nombre} {self.apellido1} {nuevo_sueldo}$/h")

    def calcula_sueldo(self):
        horas_trabajadas= self.calcula_tiempo_trabajado/3600
        return horas_trabajadas*self.sueldo_hora + self.dietas
    

print(__name__)

#lo que esté dentro el if no se ejecuta al importar la clase
if __name__== "__main":
    director = Persona('Juan', 'Pérez', 'López')
    secretario = Persona('Juanito', 'Pérez', 'García')

    secretario.ficha()
    secretario.trabajando
    secretario.fichajes_entrada
    secretario.fichajes_salida

    secretario.calcula_tiempo_trabajado()
    secretario.dietas

    print(secretario.calcula_sueldo())
    secretario.asignar_sueldo(20)



