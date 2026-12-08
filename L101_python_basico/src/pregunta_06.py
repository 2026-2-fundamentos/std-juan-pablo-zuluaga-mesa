from ._datos import leer_registros


def pregunta_06():
    """
    La quinta columna (`metrics`) contiene pares `clave:valor` separados por
    comas. Para cada clave, encuentre el valor mínimo y el valor máximo que
    aparecen en todo el archivo. Retorne una lista de tuplas
    `(clave, mínimo, máximo)` ordenada alfabéticamente por la clave.

    Observe que el orden es mínimo y luego máximo, al contrario de la
    pregunta 5.

    Ejemplo del formato de la respuesta:

        [("aaa", 1, 9), ("bbb", 1, 9), ...]
    """

    valores = {}
    for registro in leer_registros():
        for clave, numero in registro["metrics"].items():
            valores.setdefault(clave, []).append(numero)
    return [(clave, min(lista), max(lista)) for clave, lista in sorted(valores.items())]
