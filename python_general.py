# Introducción a Python 🐍

## ¿Qué es Python?

Python es un lenguaje de programación de alto nivel, fácil de aprender y ampliamente utilizado en diferentes áreas como desarrollo web, análisis de datos, inteligencia artificial, automatización, creación de aplicaciones y desarrollo de software.

Una de sus principales características es que su sintaxis es sencilla y cercana al lenguaje humano, lo que permite que los principiantes puedan aprender programación de una manera más clara.

---

## Objetivo de este programa

Este programa contiene ejemplos básicos y fundamentales de Python explicados paso a paso. Su propósito es servir como una guía de aprendizaje donde se pueden observar las principales estructuras y herramientas del lenguaje.

A través de este código se estudian conceptos como:

- Comentarios
- Variables y tipos de datos
- Operadores matemáticos
- Comparaciones
- Condicionales
- Listas, tuplas, diccionarios y conjuntos
- Ciclos `for` y `while`
- Funciones
- Programación orientada a objetos
- Manejo de errores
- Importación de módulos
- Entrada y salida de datos
- Manejo de archivos
- Comprensiones de listas
- Funciones lambda
- Recorridos avanzados con `enumerate()` y `zip()`
- Rangos
- Formato de texto con `f-string`

---

## ¿Cómo leer este código?

Cada sección del programa representa un concepto diferente de Python.

La estructura general es:

1. **Explicación del concepto**
   - Se describe qué herramienta o característica de Python se está utilizando.

2. **Ejemplo práctico**
   - Se muestra un pequeño fragmento de código para observar cómo funciona.

3. **Ejecución del resultado**
   - Se utilizan funciones como `print()` para visualizar los valores obtenidos.

---

## Conceptos básicos antes de empezar

### Variables

Una variable es un espacio donde Python guarda información que puede ser utilizada posteriormente.

Ejemplo:

```python
nombre = "Juan"
edad = 20
```

En este caso:

- `nombre` guarda un texto.
- `edad` guarda un número.

---

### Tipos de datos

Python trabaja con diferentes tipos de información:

| Tipo | Descripción | Ejemplo |
|---|---|---|
| `str` | Texto | `"Hola"` |
| `int` | Número entero | `10` |
| `float` | Número decimal | `3.14` |
| `bool` | Verdadero o falso | `True` |

---

## Ejecutar el programa

Para ejecutar este código se necesita tener instalado Python.

Desde una terminal se puede ejecutar con:

```bash
python programa.py
```

También se puede utilizar un entorno de desarrollo como:

- Visual Studio Code
- PyCharm
- Jupyter Notebook
- Google Colab

---

## Recomendación de aprendizaje

La mejor forma de aprender Python es modificar los ejemplos, cambiar valores, crear nuevas funciones y experimentar con el código.

La programación se aprende practicando: cada error es una oportunidad para entender mejor cómo funciona el lenguaje.

---

## Autor del material

Este documento fue creado por el **Ingeniero Alejandro Rojas** como una guía introductoria para estudiar los fundamentos de Python mediante ejemplos prácticos.

Su objetivo es facilitar el aprendizaje de programación explicando los conceptos principales del lenguaje de una manera clara, organizada y progresiva.
"""

# ==========================================
# PROGRAMA COMPLETO EXPLICANDO PYTHON
# ==========================================

# ------------------------------------------
# 1. Comentarios
# ------------------------------------------
# Los comentarios sirven para escribir explicaciones dentro del código y Python no los ejecuta.

# Esto es un comentario de una línea.
"""
Esto es un comentario
de varias líneas.
"""

# ------------------------------------------
# 2. Variables
# ------------------------------------------
# Las variables almacenan datos en la memoria para poder utilizarlos durante el programa.

nombre = "Juan"      # Cadena de texto (str)
edad = 20            # Número entero (int)
altura = 1.75        # Número decimal (float)
es_estudiante = True # Valor verdadero o falso (bool)

print(nombre)
print(edad)

# ------------------------------------------
# 3. Operadores
# ------------------------------------------
# Los operadores permiten realizar operaciones matemáticas y trabajar con valores.

a = 10
b = 3

print(a + b)   # Suma
print(a - b)   # Resta
print(a * b)   # Multiplicación
print(a / b)   # División
print(a // b)  # División entera
print(a % b)   # Residuo
print(a ** b)  # Potencia

# ------------------------------------------
# 4. Comparaciones
# ------------------------------------------
# Los operadores de comparación sirven para comparar valores y devolver True o False.

print(a == b)  # Igual
print(a != b)  # Diferente
print(a > b)   # Mayor
print(a < b)   # Menor

# ------------------------------------------
# 5. Condicionales
# ------------------------------------------
# Los condicionales permiten ejecutar diferentes instrucciones según una condición.

if edad >= 18:
    print("Es mayor de edad")
else:
    print("Es menor de edad")

# ------------------------------------------
# 6. Listas
# ------------------------------------------
# Las listas son colecciones ordenadas que permiten guardar varios valores modificables.

frutas = ["Manzana", "Pera", "Banano"]

print(frutas[0])      # Primer elemento
frutas.append("Uva")  # Agregar elemento

print(frutas)

# ------------------------------------------
# 7. Tuplas
# ------------------------------------------
# Las tuplas son colecciones ordenadas que no pueden modificarse después de crearse.

coordenadas = (10, 20)

print(coordenadas)

# ------------------------------------------
# 8. Diccionarios
# ------------------------------------------
# Los diccionarios almacenan datos mediante claves y valores.

persona = {
    "nombre": "Ana",
    "edad": 25,
    "ciudad": "Bogotá"
}

print(persona["nombre"])

# ------------------------------------------
# 9. Conjuntos (Set)
# ------------------------------------------
# Los conjuntos almacenan valores únicos y eliminan elementos repetidos.

numeros = {1, 2, 3, 4, 4}

print(numeros)

# ------------------------------------------
# 10. Ciclo FOR
# ------------------------------------------
# El ciclo for permite repetir instrucciones recorriendo elementos de una colección.

for fruta in frutas:
    print(fruta)

# ------------------------------------------
# 11. Ciclo WHILE
# ------------------------------------------
# El ciclo while repite instrucciones mientras una condición sea verdadera.

contador = 1

while contador <= 5:
    print(contador)
    contador += 1

# ------------------------------------------
# 12. Funciones
# ------------------------------------------
# Las funciones son bloques de código reutilizables que realizan una tarea específica.

def sumar(x, y):
    return x + y

resultado = sumar(5, 7)

print(resultado)

# ------------------------------------------
# 13. Parámetros por defecto
# ------------------------------------------
# Los parámetros por defecto permiten asignar valores automáticos a una función.

def saludar(nombre="Invitado"):
    print("Hola", nombre)

saludar()
saludar("Carlos")

# ------------------------------------------
# 14. Clases y Objetos (POO)
# ------------------------------------------
# Las clases crean estructuras para representar objetos con atributos y comportamientos.

class Persona:

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def presentarse(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")

persona1 = Persona("Laura", 30)
persona1.presentarse()

# ------------------------------------------
# 15. Manejo de excepciones
# ------------------------------------------
# Las excepciones permiten controlar errores para evitar que el programa se detenga.

try:
    numero = int(input("Escribe un número: "))
    print(numero)
except ValueError:
    print("No escribiste un número válido.")

# ------------------------------------------
# 16. Importar módulos
# ------------------------------------------
# Los módulos permiten utilizar funciones y herramientas creadas en otros archivos de Python.

import math

print(math.sqrt(25))
print(math.pi)

# ------------------------------------------
# 17. Entrada de datos
# ------------------------------------------
# La función input permite recibir información escrita por el usuario.

nombre = input("¿Cómo te llamas? ")

print("Hola", nombre)

# ------------------------------------------
# 18. Archivos
# ------------------------------------------
# Python permite crear, leer y modificar archivos usando open().

with open("archivo.txt", "w") as archivo:
    archivo.write("Hola Python")

with open("archivo.txt", "r") as archivo:
    contenido = archivo.read()

print(contenido)

# ------------------------------------------
# 19. List Comprehension
# ------------------------------------------
# Permite crear listas nuevas de forma corta usando ciclos y expresiones.

cuadrados = [x**2 for x in range(1, 6)]

print(cuadrados)

# ------------------------------------------
# 20. Lambda
# ------------------------------------------
# Lambda crea funciones pequeñas de una sola línea sin necesidad de usar def.

multiplicar = lambda x, y: x * y

print(multiplicar(4, 5))

# ------------------------------------------
# 21. Enumerate
# ------------------------------------------
# Enumerate permite obtener el índice y el valor de cada elemento al recorrer una lista.

for indice, fruta in enumerate(frutas):
    print(indice, fruta)

# ------------------------------------------
# 22. Zip
# ------------------------------------------
# Zip permite unir dos o más listas relacionadas para recorrerlas al mismo tiempo.

nombres = ["Ana", "Luis", "Pedro"]
edades = [20, 25, 30]

for nombre, edad in zip(nombres, edades):
    print(nombre, edad)

# ------------------------------------------
# 23. Rangos
# ------------------------------------------
# Range genera una secuencia de números que normalmente se usa en ciclos.

for i in range(5):
    print(i)

# ------------------------------------------
# 24. Formato de texto (f-string)
# ------------------------------------------
# Las f-string permiten insertar variables dentro de textos de forma sencilla.

nombre = "María"
edad = 22

print(f"{nombre} tiene {edad} años.")

# ------------------------------------------
# 25. Programa terminado
# ------------------------------------------
# Esta línea muestra un mensaje indicando que la ejecución del programa terminó.

print("Fin del programa.")
