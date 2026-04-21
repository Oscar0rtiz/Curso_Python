#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Mar 13 17:46:48 2023

@author: laptop
"""

############
# Herencia #
############
"""
La Herencia permite definir clases con características derivadas de otras que 
no necesitan definirse en las clases herederas. Aunque pueden sobreescribirse.
"""
#----------------------------
# Clase padre (o superclase)
#----------------------------
class Mamifero:
    def __init__(self, comestible):
        self.patas = 4
        self.cola = True
        self.comestible = comestible

    # Los métodos correr y saltar son heredables por cualquier mamífero
    def correr(self):
        print("Este animal corre")

    def saltar(self):
        print("Este animal salta")
    
    def me_lo_como(self):
        if self.comestible:
            print("Te has comido un mamífero")
        else:
            print("No puedes comerte este animal")    

#---------------------------
# Clases hijo (o subclases)
#---------------------------
class Animal_de_granja(Mamifero):
    def __init__(self, comestible):
        self.patas = 4
        self.cola = True
        self.comestible = comestible
        self.en_choza = False

    # Hay dos métodos nuevos que permiten modificar un atributo que no existía en la superclase
    # Los heredarán las subclases
    def guardar_en_choza(self):
        self.en_choza = True

    def sacar_de_choza(self):
        self.en_choza = False

    def me_lo_como(self):
        if self.comestible:
            print("Te has comido un animal de granja")
        else:
            print("No puedes comerte este animal")


class Animal_domestico(Animal_de_granja):
    def __init__(self, nombre):
        self.nombre = nombre
        self.patas = 4
        self.cola = True
        self.comestible = False
        self.en_choza = False
        self.en_casa = False

    # Hay dos métodos nuevos que permiten modificar un atributo que no existía en la superclase
    def guardar_en_casa(self):
        self.en_casa = True

    def sacar_de_casa(self):
        self.en_casa = False

    def me_lo_como(self):
        print(f"No te puedes comer a {self.nombre}")
        raise NotImplementedError("Este método no está disponible en la subclase")


ciervo = Mamifero(comestible = True)
ciervo.comestible
ciervo.correr()
# El ciervo no se puede meter en una choza
ciervo.guardar_en_choza()
ciervo.me_lo_como()

raton = Mamifero(comestible = False)
raton.correr()
raton.saltar()
raton.me_lo_como()

cerdo = Animal_de_granja(comestible = True)
cerdo.comestible
cerdo.correr()
cerdo.cola

cerdo.en_choza
cerdo.guardar_en_choza()
cerdo.en_choza
cerdo.sacar_de_choza()
cerdo.en_choza

cerdo.guadar_en_casa()

cerdo.me_lo_como()

burro = Animal_de_granja(comestible = False)
burro.me_lo_como()

perro = Animal_domestico("Lassie")
perro.patas
# Este atributo no tiene un método que lo modifique
perro.comestible
perro.nombre

# Los métodos heredados siguen funcionando
perro.en_choza
perro.guardar_en_choza()
perro.en_choza
perro.sacar_de_choza()
perro.en_choza

perro.correr()
perro.saltar()

# Y además tieme métodos nuevos
perro.en_casa
perro.guardar_en_casa()
perro.en_casa
perro.sacar_de_casa()
perro.en_casa

perro.me_lo_como()


# ____________________________________________________
# Para no tener que reescribir la funcion __init__

class Mamifero:
    def __init__(self, comestible):
        self.patas = 4
        self.cola = True
        self.comestible = comestible

    # Los métodos correr y saltar son heredables por cualquier mamífero
    def correr(self):
        print("Este animal corre")

    def saltar(self):
        print("Este animal salta")
    
    def me_lo_como(self):
        if self.comestible:
            print("Te has comido un mamífero")
        else:
            print("No puedes comerte este animal")    


class Animal_de_granja(Mamifero):
    def __init__(self, comestible):
        super().__init__(comestible)  # Llamamos al constructor de la clase padre
        self.en_choza = False  # Agregamos el atributo adicional

    def guardar_en_choza(self):
        self.en_choza = True

    def sacar_de_choza(self):
        self.en_choza = False

    def me_lo_como(self):
        if self.comestible:
            print("Te has comido un animal de granja")
        else:
            print("No puedes comerte este animal")


class Animal_domestico(Animal_de_granja):
    def __init__(self, nombre):
        super().__init__(False)  # Llamamos al constructor de la clase padre
        self.nombre = nombre
        self.en_casa = False
        self.patas = 3

    def guardar_en_casa(self):
        self.en_casa = True

    def sacar_de_casa(self):
        self.en_casa = False

    def me_lo_como(self):
        print(f"No te puedes comer a {self.nombre}")
        raise NotImplementedError("Este método no está disponible en la subclase")


# Los objetos son instancias de su clase y de las clases de las que hereda su clase
isinstance(perro, Animal_domestico)
isinstance(perro, Animal_de_granja)
isinstance(perro, Mamifero)

isinstance(cerdo, Animal_domestico)
isinstance(cerdo, Animal_de_granja)
isinstance(cerdo, Mamifero)

isinstance(ciervo, Animal_domestico)
isinstance(ciervo, Animal_de_granja)
isinstance(ciervo, Mamifero)

issubclass(Animal_domestico, Animal_de_granja)
issubclass(Animal_de_granja, Mamifero)
issubclass(Animal_domestico, Mamifero)

#############
# Ejercicio #
#___________#
# Si transferimos a nuestra aplicacion de personal, puedo crear la clase empleado
# y a partir de ella crear clases herederas según cargo.
# Las clases "hijo" serán Directivo, Oficinista, Peon

# El directivo, tiene coche de empresa, y métodos asociados a él.
# El oficinista tiene bonuses
# El peón tiene guardias... etc

from POO.Empleado import Empleado
from datetime import datetime

class Coche:
    def __init__(self,marca,modelo,longitud,precio):
        self.marca = marca
        self.modelo = modelo
        self.longitud = longitud
        self.precio= precio
        print(f"Se ha registrado un coche {self.marca} modelo {self.modelo} longitud {self.longitud} y precio de {self.precio}.")

    def __len__(self):
        return int(self.longitud*100)
    
    def __le__(self, otro):
        return self.precio > otro.precio
    
    def __del__(self):
        print(f"El coche {self.marca} {self.modelo} se ha borrado de la memoria")

class Directivo(Empleado):
    def __init__(self, nombre, apellido1, apellido2=""):
        super().__init__(nombre, apellido1, apellido2)       #El self se elimina porque el super ya lo llama por lo tanto no hace falta volver a enviar el self
        self.coche_empresa = ""
    
    def asignar_coche(self, marca, modelo, longitud, precio):
        self.coche_empresa= Coche(marca, modelo, longitud, precio)
    


class Oficinista(Empleado):
    def __init__(self, nombre, apellido1, apellido2=""):
        super().__init__(nombre, apellido1, apellido2)          #El self se elimina porque el super ya lo llama por lo tanto no hace falta volver a enviar el self
        self.bonus = 0
    
    def asignar_bonus(self):
        self.bonus += float(input("¿Qué bonus quieres asignar ($)?: "))
        print(f"Has asignado ya {self.bonus}$ de bonus a {self.nombre}")
    
    def calcula_sueldo(self):
        sueldo_sin_bonus=super().calcula_sueldo()
        return sueldo_sin_bonus + sueldo_sin_bonus


class Peon(Empleado):
    def __init__(self, nombre, apellido1, apellido2=""):
        super().__init__(nombre, apellido1, apellido2)       #El self se elimina porque el super ya lo llama por lo tanto no hace falta volver a enviar el self
        self.guardias = 0
    
    def calcula_sueldo(self):
        sueldo_sin_guardias=super().calcula_sueldo()
        return sueldo_sin_guardias + 10*self.guardias

    def ficha(self):
        super().ficha()
        if self.trabajando and datetime.now().hour >= 20:
            self.guardias +=1

        

        


    





