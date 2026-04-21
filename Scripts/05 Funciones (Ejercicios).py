"""
Spyder Editor

This is a temporary script file.
"""

# 1. Calculadora Simple:
"""
Crea una función que pueda realizar operaciones básicas como suma, resta, 
multiplicación y división. 
Pedirá al usuario elegir una operación a partir de un listado y luego pedirá los valores a operar.


Utiliza funciones separadas para cada operación.


def pedir_opcion():
    opcion = ""
    while opcion not in ["1", "2", "3", "4", "s", "S"]:
        print("""
            Elige la operación a realizar:
            1 = Suma
            2 = Resta
            3 = Multiplicación
            4 = División
            S = Salir
        """)
        opcion = input("Elige una opción: ")
    return opcion



def pedir_valores():
    num1 = float(input("Introduce el primer número: "))
    num2 = float(input("Introduce el segundo número: ").replace(",", "."))
    return num1, num2

def suma(num1, num2):
    return num1 + num2

def resta(num1, num2): 
    return num1 - num2

def multiplicacion(num1, num2):
    return num1 * num2

def division(num1, num2):
    return num1 / num2


def calculadora():
    opcion = pedir_opcion()
    if opcion in "sS":
        print("Gracias por usar la calculadora")
        return
    num1, num2 = pedir_valores()
    if opcion == "1":
        print(f"La suma de {num1} y {num2} es {suma(num1, num2)}")
    if opcion == "2":
        print(f"La resta de {num1} y {num2} es {resta(num1)}")
    if opcion == "3":
        print(f"La multiplicacion de {num1} y {num2} es {multiplicacion(num1, num2)}")
    if opcion == "4":
        if num2 == 0:
            print("No se puede dividir por cero")
            return
        else:
            print(f"La division de {num1} y {num2} es {division(num1, num2)}")

calculadora()



# 2. Número Primo:
"""
Escribe una función que determine si un número dado es primo o no. 
Pedirá al usuario que ingrese un número y muestra un mensaje 
indicando si es primo o no.
"""

def es_primo(numero):
    factor = 2
    while factor**2 < numero:
        if numero % factor == 0:
            print(f"{numero} no es primo")
            print(f"porque {factor} es factor de {numero}")
            return False        
        factor += 1
    return True


def lista_primos(final):
    primos = []
    candidato_a_primo = 2
    while candidato_a_primo < final:
        if es_primo(candidato_a_primo):
            primos.append(candidato_a_primo)
        candidato_a_primo += 1
    return primos

lista_primos(200)


# 3. Cálculo del Área:
"""
Implementa funciones para calcular el área de diferentes formas geométricas 
como círculo, cuadrado y triángulo. Pide al usuario que elija la forma y 
luego ingrese los valores necesarios.
"""

def pedir_opcion():
    opcion = ""
    while opcion not in ["1", "2", "3", "4", "s", "S"]:
        print("""
            Elige la figura a calcular:
            1 : Circulo
            2 : Cuadrado
            3 : Triángulo
            S : Salir
        """)
        opcion = input("Elige una figura: ")
    return opcion


from math import pi

def area_cir(radio):
    return pi * radio**2

def area_cuadrado(lado):
    return lado**2

def area_triangulo(base, altura):
    return base * altura / 2


def circulo():
    radio = float(input("Introduce el radio: "))
    print(f"El área del círculo es {area_cir(radio)}")

def cuadrado():
    lado = float(input("Introduce el lado: "))
    print(f"El área del cuadrado es {area_cuadrado(lado)}")

def triangulo():
    base = float(input("Introduce la base: "))
    altura = float(input("Introduce la altura: "))
    print(f"El área del triángulo es {area_triangulo(base, altura)}")

def calculadora_areas():
    operacion = {"1": circulo, "2": cuadrado, "3": triangulo}
    opcion = pedir_opcion()
    if opcion in ["s", "S"]:
        print("Adiós")
        return
    else: 
        operacion[opcion]()
    

calculadora_areas()


# 4. Inversión de Cadena:
"""
Crea una función que tome una cadena como entrada y devuelva la cadena invertida. 
Por ejemplo, si la entrada es "python", la salida debería ser "nohtyp".
"""

def inversor(cadena):
    invertida = ""
    for letra in cadena:
        invertida = letra + invertida
    return invertida

inversor("python")


cadena = "python"
cadena[::-1]


# 5. Contador de Palabras:
"""
Desarrolla una función que cuente el número de palabras en una oración. 
Pide al usuario que ingrese una oración y muestra el resultado.
"""

def conta_palabras():
    oracion = input("Ingrese una oración: ")
    oracion = oracion.strip()
    
    while "  " in oracion:
        oracion = oracion.replace("  ", " ")
        print(oracion)
    palabras = oracion.split(" ")
    print(palabras) # para ver las palabras
    print(f"La oración tiene {len(palabras)} palabras")

conta_palabras()

# 6. Fibonacci:
"""
Implementa una función para generar los primeros n números de la 
secuencia de Fibonacci. Pide al usuario que ingrese el valor de n.
"""



# 7. Ordenar Lista:
"""
Escribe una función que ordene una lista de números de manera ascendente 
o descendente según la elección del usuario.
"""
def bubble_sort(lista, ascendente = True):
    n = len(lista)
    for i in range(n):
        # Se asume que la lista está ordenada al principio de cada pasada
        ordenado = True
        for j in range(0, n - i - 1):
            if ascendente:
                # Intercambia si el elemento actual es mayor que el siguiente (para orden ascendente)
                if lista[j] > lista[j + 1]:
                    lista[j], lista[j + 1] = lista[j + 1], lista[j]
                    ordenado = False
            else:
                # Intercambia si el elemento actual es menor que el siguiente (para orden descendente)
                if lista[j] < lista[j + 1]:
                    lista[j], lista[j + 1] = lista[j + 1], lista[j]
                    ordenado = False
        # Si no hubo intercambios, la lista ya está ordenada
        if ordenado:
            break
    return lista

# Ejemplo de uso
lista_num = [5, 4, 3, 6]
sorted_list = bubble_sort(lista_num, ascendente=False)
print(sorted_list)  # Salida: [6, 5, 4, 3]

# En realidad estamos creando una función que hace lo que ya hace `sort`
lista_num = [5, 4, 3, 6]
lista_num.sort(reverse= True)
print(lista_num)

# 8. Factorial:
"""
Crea una función para calcular el factorial de un número. 
Pide al usuario que ingrese un número y muestra el resultado.
"""


# 9. Conversión de Temperatura:
"""
Implementa funciones para convertir entre Celsius y Fahrenheit. 
Pide al usuario que ingrese la temperatura y la unidad, y luego 
realiza la conversión.
"""
def cels_a_fahr(temp_celsius):
    temp_fahr = temp_celsius * 9/5 + 32
    return temp_fahr

def fahr_a_cels(temp_fahr):
    temp_celsius = (temp_fahr - 32) * 5/9
    return temp_celsius

def conversor():
    print("Bienvenido al conversor de temperatura")
    print("1. Celsius a Fahrenheit")
    print("2. Fahrenheit a Celsius")
    opcion = input("Ingrese la opción deseada: ")
    if opcion == "1":
        temp_celsius = float(input("Ingrese la temperatura en Celsius: "))
        temp_fahr = cels_a_fahr(temp_celsius)
        print(f"{temp_celsius}°C son {temp_fahr}°F")

    elif opcion == "2":
        temp_fahr = float(input("Ingrese la temperatura en Fahrenheit: "))
        temp_celsius = fahr_a_cels(temp_fahr)
        print(f"{temp_fahr}°F son {temp_celsius}°C")

conversor()

# 10. Juego de Adivinanzas:
"""
Desarrolla un juego simple en el que el programa elige un número aleatorio 
y el jugador tiene que adivinarlo. 
Proporciona pistas sobre si el número es mayor o menor. 
Utiliza funciones para organizar el código.
"""
from random import randint

def adivinanzas():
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

adivinanzas()
