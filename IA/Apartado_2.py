# Problema 1. Procesamiento de una lista de enteros. 
# Crea una función que reciba una lista de enteros por parámetro y devuelva otra lista, de acuerdo a las siguientes acciones:

# 1. Eliminar los números negativos de la lista.
# 2. Eliminar los valores que están repeƟdos, quedándonos con uno de ellos.
# 3. Ordenar los números resultantes de menor a mayor.


def procesar_lita(numeros):
    r = []
    for n in numeros:
        if n >= 0 and n not in r:
            r.append(n)
    return sorted(r)

# Problema 2. Frecuencia de palabras en un texto.
# Escribe una función que reciba por parámetro una lista de palabras y la ruta
# a un fichero de texto y devuelva un diccionario que muestre cuántas veces 
# aparecen las distintas palabras de la lista en el fichero de texto. 
# Haz un  pequeño programa que la ponga a prueba.

import re

def frecuencia_palabras(palabras, ruta):

    frecuencias = {}
    for p in palabras:
        frecuencias[p.lower()] = 0

    with open(ruta, encoding="utf-8") as f:
        for linea in f:
            for palabra in re.findall(r"\w+", linea.lower()):
                if palabra in frecuencias:
                    frecuencias[palabra] += 1


    return dict(sorted(frecuencias.items()))


# Problema 3. Trabajo con conjuntos
# Escribe una función que reciba dos listas de enteros y devuelva un diccionario con la siguiente información (ES OBLIGATORIO USAR CONJUNTOS PARA CALCULARLOS)
# La intersección de ambos conjuntos (elementos comunes).
# La unión de ambos conjuntos (todos los elementos sin duplicados).
# La diferencia simétrica (elementos que están en uno u otro conjunto, pero no en ambos).

def operaciones_conjuntos(lista1, lista2):
    conjunto1 = set(lista1)
    conjunto2 = set(lista2)

    return {
        "interseccion": conjunto1 & conjunto2,
        "union": conjunto1 | conjunto2,
        "diferencia_simetrica": conjunto1 ^ conjunto2,
    }


# RESULTADOS

# 1
print(procesar_lita([4, -1, 2, 4, 3, -5, 2]))

# 2
resultado2 = frecuencia_palabras(["perro", "gato", "campo", "el", "caballo"], "prueba.txt")
print(resultado2)

# 3
resultado3 = operaciones_conjuntos([1, 2, 3, 4, 4], [3, 4, 5, 6])
print(resultado3)
