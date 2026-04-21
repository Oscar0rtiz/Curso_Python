# -*- coding: utf-8 -*-
"""
Created on Tue Jul 10 19:13:33 2018

@author: Aitor Donado
"""
# 1- Crear una lista con los meses del año (lista1).
lista1=["Enero", "Febrero",
        "Marzo", "Abril",
        "Mayo","Junio","Julio","Agosto",
        "Septiembre","Octubre","Noviembre","Diciembre"]

# 2- Crear un alias de la lista (lista2).
lista2 = lista1

# 3- Clonar la lista (lista3).
lista3 = lista1[:]
lista3 = lista1.copy()

# 4- Añadir a la lista1 “Fin de Año”.
lista1.append("Fin de Año")

# 5- Mostrar la lista2 y la lista3. Veremos que son diferentes

lista1
lista2
lista3