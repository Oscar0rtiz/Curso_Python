# 1- Crear una lista (lista1) con los nombres de los meses del año.
lista1=["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]

# 2- Crear un alias (lista2) que sea copia por referencia de la lista.
lista2=lista1

# 3- Clonar la lista1 (lista3).

lista3=lista1[:] #desempaquetamos lista 1
lista3=lista1.copy() #agregamos cada elemento de la lista1 a la lista 3

"""
from copy import deepcopy       Usar esto es valido pero se usa más para cuando se tienen más datos
lista3=deepcopy(lista1)
"""

# 4- Añadir a la lista1 “Fin de Año”.
lista1.append("Fin de año")

# 5- Mostrar la lista2 y la lista3. Veremos que son diferentes
print(lista2)
print(lista3)


