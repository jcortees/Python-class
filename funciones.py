"""
Las funciones son bloques de código reutilizables que nos permiten encapsular tareas 
específicas y ejecutarlas cuando sea necesario. Las funciones nos ayudan a organizar 
nuestro código, evitar la repetición y hacer que nuestros programas sean más modulares 
y fáciles de mantener.
"""

# Definición de una función y llamada a la función
#Para definir una función en Python, utilizamos la palabra clave def seguida del 
# nombre de la función y paréntesis. Opcionalmente, podemos especificar parámetros 
# dentro de los paréntesis. El bloque de código de la función se indenta después de los dos puntos.

def saludo():
    print("¡Hola, mundo!")

#Para llamar a una función, simplemente escribimos el nombre de la función seguido de paréntesis:
saludo()  # Imprime "¡Hola, mundo!"

#parámetros y argumentos
"""
Las funciones pueden aceptar parámetros, que son valores que se pasan a la función cuando 
se la llama. Los parámetros se especifican dentro de los paréntesis en la definición de la función.
"""
def saludo(nombre):
    print(f"¡Hola, {nombre}!")
#Al llamar a la función, proporcionamos los argumentos correspondientes a los parámetros:

saludo("Juan")  # Imprime "¡Hola, Juan!"
saludo("María")  # Imprime "¡Hola, María!"

#Valores de retorno
"""
Las funciones pueden devolver valores utilizando la palabra clave return. El valor de 
retorno puede ser utilizado por el código que llama a la función. 
"""
def suma(a, b):
    return a + b

resultado = suma(3, 4)
print(resultado)  # Imprime 7