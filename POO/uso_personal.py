from POO.personal import Persona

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

