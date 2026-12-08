from ._datos import leer_registros


def pregunta_09():
    """
    Cuente cuántas veces aparece cada clave en la quinta columna (`metrics`)
    de todo el archivo. Retorne un diccionario `{clave: cantidad}` con las
    claves en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"aaa": 13, "bbb": 16, "ccc": 23, ...}
    """

    conteo = {}
    for registro in leer_registros():
        for clave in registro["metrics"]:
            conteo[clave] = conteo.get(clave, 0) + 1
    return dict(sorted(conteo.items()))
