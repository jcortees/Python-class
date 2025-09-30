#FOR
"""
El bucle for se utiliza para iterar sobre una secuencia (como una lista, una tupla o una cadena) 
o cualquier objeto iterable. La sintaxis básica es la siguiente:
"""
#SINTAXIS
"""
for variable in secuencia:

    # Bloque de código a repetir
    instrucciones
"""
#EJEMPLO
frutas = ["manzana", "banana", "naranja"]

for fruta in frutas:
    print(fruta)
print("--------------------------------------------------------------------------")
#While
"""
El bucle while se utiliza para repetir un bloque de código mientras una condición sea verdadera.
"""
#SINTAXIS
"""
while condicion:

    # Bloque de código a repetir
    instrucciones
"""
#EJEMPLO
contador = 0

while contador < 5:

    print(contador)
    contador += 1

print("----------------------------------------------------")
#BREAK
"""
La instrucción break se utiliza para salir prematuramente de un bucle, independientemente 
de la condición. Cuando se encuentra un break, el bucle se detiene y el flujo de ejecución 
continúa con la siguiente instrucción fuera del bucle.
"""
#EJEMPLO
contador = 0


while True:

    print(contador)
    contador += 1


    if contador == 5:
        break

print("----------------------------------------------------")
#Continue
"""
La instrucción continue se utiliza para saltar el resto del bloque de código dentro 
de un bucle y pasar a la siguiente iteración.
"""
#EJEMPLO
for i in range(10):

    if i % 2 == 0:
        continue
    print(i)

#Pass
"""
La instrucción pass es una operación nula que no hace nada. Se utiliza como marcador
de posición cuando se requiere una instrucción sintácticamente, pero no se desea 
realizar ninguna acción.
"""
#Ejemplo:

for i in range(5):
    pass    