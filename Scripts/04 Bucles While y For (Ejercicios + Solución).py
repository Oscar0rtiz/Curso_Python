#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Feb 26 14:48:07 2023

@author: laptop
"""

# 1. Contador de números pares e impares:
"""
Escribe un programa que utilice un bucle for o while para contar y mostrar 
la cantidad de números pares e impares en un rango específico, 
por ejemplo, del 1 al 100.
"""

numero = 10

pares = []
impares = []
contador = 0
while contador < numero:
    contador = contador + 1
    if contador % 2 == 0:
        print(f"{contador} es par")
        pares.append(contador)
    else:
        print(f"{contador} es impar")
        impares.append(contador)


#----------- CON FOR ----------------------
numero = 10

pares = []
impares = []

for candidato in range(numero):
    if candidato % 2 == 0:
        print(f"{candidato} es par")
        pares.append(candidato)
    else:
        print(f"{candidato} es impar")
        impares.append(candidato)

# 2. Suma de números primos:
"""
Crea un programa que solicite al usuario un número y utilice un bucle 
while para sumar todos los números primos menores o iguales al número 
ingresado.
"""

candidato_a_primo = 65

factor = 2
es_primo = True
while factor < candidato_a_primo:
    if candidato_a_primo % factor == 0:
        print(f"{candidato_a_primo} no es primo")
        print(f"porque {factor} es factor de {candidato_a_primo}")
        es_primo = False
        break
    factor += 1

if es_primo:
    print(f"{candidato_a_primo} es primo")

#------------------------------------

primos = []
final = 100

candidato_a_primo = 2
while candidato_a_primo < final:
    factor = 2
    es_primo = True
    while factor**2 < candidato_a_primo:
        if candidato_a_primo % factor == 0:
            print(f"{candidato_a_primo} no es primo")
            print(f"porque {factor} es factor de {candidato_a_primo}")
            es_primo = False
            break
        factor += 1
    if es_primo:
        primos.append(candidato_a_primo)
    candidato_a_primo += 1



# 3. Tabla de multiplicar:
"""
Pide al usuario que ingrese un número y luego muestra la tabla de 
multiplicar de ese número del 1 al 10 utilizando un bucle for.
"""

tabla = input("¿De qué número quieres la tabla de multiplicar? ")
tabla = int(tabla)
for i in range(1,11):
    print(f"{tabla} x {i} = {tabla*i}")

# 4. Generador de patrones:
"""
Escribe un programa que solicite al usuario un número y utilice 
un bucle for o while para generar patrones como el siguiente, donde 
el número ingresado determine la cantidad de filas:
"""
1
22
333
4444
55555

numero = input("Dame un número del 1 al 10: ")

contador = 0
while contador <= int(numero):
    print(contador*str(contador))
    contador = contador +1

print(0*"0")

# 5. Adivina el número:
"""
Crea un juego en el que el programa genera un número aleatorio y el 
usuario tiene que adivinarlo. Utiliza un bucle while para que el usuario 
pueda seguir intentando hasta que adivine el número. Proporciona pistas 
para indicar si el número a adivinar es mayor o menor que el intento del 
usuario.
"""
from random import randint

oculto = randint(0, 100)



while True:
    numero = int(input("Dame un número del 1 al 100: "))
    if numero == oculto:
        print("Has acertado")
        break
    elif numero > oculto:
        print("El número es menor")
        continue
    else:
        print("El número es mayor")


