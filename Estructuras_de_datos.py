#Estructuras de datos
"""
Las estructuras de datos nos permiten organizar y almacenar datos de manera eficiente 
en nuestros programas. Python proporciona varias estructuras de datos integradas, como 
listas, tuplas, diccionarios y conjuntos, cada una con sus propias características y usos
"""
print("Listas: ")
"""
Una lista es una estructura de datos mutable y ordenada que permite almacenar una colección 
de elementos. Los elementos de una lista pueden ser de diferentes tipos de datos y se encierran 
entre corchetes [], separados por comas.
"""
#EJEMPLO
frutas = ["manzana", "banana", "naranja"]
#Para acceder a los elementos de una lista, utiliza el índice del elemento entre corchetes. 
#Los índices comienzan desde 0.

print(frutas[0])  # Imprime "manzana"
print(frutas[1])  # Imprime "banana"
print(frutas[2])  # Imprime "naranja"

print("---------------------------------INVERSA------------------------------------------------")
#También puedes acceder a los elementos desde el final de la lista utilizando índices negativos.
#El índice -1 representa el último elemento, -2 representa el penúltimo, y así sucesivamente.

print(frutas[-1])  # Imprime "naranja"
print(frutas[-2])  # Imprime "banana"
print(frutas[-3])  # Imprime "manzana"
print("---------------------------------------------------------------------------------")
print("Métodos de listas: \n")
"""
Las listas en Python tienen varios métodos incorporados que nos permiten manipular y modificar 
los elementos de la lista. Algunos métodos comunes son:
"""
"""
append(elemento): agrega un elemento al final de la lista.
insert(indice, elemento): inserta un elemento en una posición específica de la lista.
remove(elemento): elimina la primera aparición de un elemento en la lista.
pop(indice): elimina y devuelve el elemento en una posición específica de la lista.
sort(): ordena los elementos de la lista en orden ascendente.
reverse(): invierte el orden de los elementos en la lista.
"""
#EJEMPLO
frutas = ["manzana", "banana", "naranja"]


frutas.append("pera")
print(frutas)  


frutas.insert(1, "uva")
print(frutas)  


frutas.remove("banana")
print(frutas)  

fruta_eliminada = frutas.pop(2)
print(frutas)  
print(fruta_eliminada)  


frutas.sort()
print(frutas)  


frutas.reverse()
print(frutas)  # Imprime ["uva", "pera", "manzana"]

print("----------------------------------Listas de comprensión-----------------------------------------------")
"""
Las listas de comprensión son una forma concisa de crear nuevas listas basadas en una 
secuencia existente. Permiten filtrar y transformar los elementos de una lista en una 
sola línea de código.
"""
#SINTAXIS
#nueva_lista = [expresion for elemento in secuencia if condicion]
#EJEMPLO
numeros = [1, 2, 3, 4, 5]
cuadrados = [x ** 2 for x in numeros if x % 2 == 0]
print(cuadrados)  

#TUPLAS
mi_tupla = (1, 2, 3, 2, 4, 2)


print (mi_tupla.index(1))   # Salida: 1

print (mi_tupla.index(2, 2))   #Salida: 3

print (mi_tupla.index(2, 2, 4))   #Salida: 3
print (mi_tupla.count(2))
print (len(mi_tupla))

print("---------------------------------DICCIONARIOS------------------------------------------------")
"""
Un diccionario es una estructura de datos mutable y no ordenada que permite almacenar pares de 
clave-valor. Cada elemento en un diccionario consiste en una clave única y su valor correspondiente. 
Los diccionarios se encierran entre llaves {}, y los pares clave-valor se separan por comas.
"""
#Para crear un diccionario, utiliza llaves y separa las claves y valores con dos puntos.

persona = {"nombre": "Juan", "edad": 25, "ciudad": "Madrid"}

#Para acceder a los valores de un diccionario, utiliza la clave correspondiente entre corchetes:

print(persona["nombre"])  # Imprime "Juan"
print(persona["edad"])    # Imprime 25
print(persona["ciudad"])  # Imprime "Madrid"

#METODOS
"""
keys(): devuelve una vista de todas las claves del diccionario.
values(): devuelve una vista de todos los valores del diccionario.
items(): devuelve una vista de todos los pares clave-valor del diccionario.
update(otro_diccionario): actualiza el diccionario con los pares clave-valor de otro diccionario.
"""
#EJEMPLO

persona = {"nombre": "Juan", "edad": 25, "ciudad": "Madrid"}
print(persona.keys())    # Imprime dict_keys(['nombre', 'edad', 'ciudad'])
print(persona.values())  # Imprime dict_values(['Juan', 25, 'Madrid'])
print(persona.items())   # Imprime dict_items([('nombre', 'Juan'), ('edad', 25), ('ciudad', 'Madrid')])
persona.update({"edad": 26, "profesion": "Ingeniero"})
print(persona)  # Imprime {'nombre': 'Juan', 'edad': 26, 'ciudad': 'Madrid', 'profesion': 'Ingeniero'}

print("---------------------------------CONJUNTOS------------------------------------------------")
"""
Un conjunto es una estructura de datos mutable y no ordenada que permite almacenar una colección 
de elementos únicos. Los conjuntos se encierran entre llaves {} o se crean utilizando la función 
set().
"""
#Creacion de un conjunto
frutas = {"manzana", "banana", "naranja"}
numeros = set([1, 2, 3, 4, 5])

"""
Los conjuntos admiten operaciones matemáticas de conjuntos, como la unión (|), 
la intersección (&), la diferencia (-) y la diferencia simétrica (^).
"""
#EJEMPLO
conjunto1 = {1, 2, 3}
conjunto2 = {3, 4, 5}


union = conjunto1 | conjunto2
print(union)  # Imprime {1, 2, 3, 4, 5}


interseccion = conjunto1 & conjunto2
print(interseccion)  # Imprime {3}


diferencia = conjunto1 - conjunto2
print(diferencia)  # Imprime {1, 2}


diferencia_simetrica = conjunto1 ^ conjunto2
print(diferencia_simetrica)  # Imprime {1, 2, 4, 5}

#METODOS
"""
add(elemento): agrega un elemento al conjunto.
remove(elemento): elimina un elemento del conjunto. Si el elemento no existe, genera un error.
discard(elemento): elimina un elemento del conjunto si está presente. Si el elemento no existe, no hace nada.
clear(): elimina todos los elementos del conjunto.
"""
#EJEMPLO
frutas = {"manzana", "banana", "naranja"}


frutas.add("pera")
print(frutas)  # Imprime {"manzana", "banana", "naranja", "pera"}


frutas.remove("banana")
print(frutas)  # Imprime {"manzana", "naranja", "pera"}


frutas.discard("uva")
print(frutas)  # Imprime {"manzana", "naranja", "pera"}


frutas.clear()
print(frutas)  # Imprime set()