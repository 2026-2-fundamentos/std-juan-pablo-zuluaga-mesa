from ._datos import leer_registros


def pregunta_11():
    """
    La cuarta columna (`codes`) contiene letras minúsculas separadas por
    comas. Para cada una de esas letras, sume los valores de la segunda
    columna (`value`) de los registros en los que aparece. Retorne un
    diccionario `{letra: suma}` con las letras en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"a": 122, "b": 49, "c": 91, ...}
    """

    sumas = {}
    for registro in leer_registros():
        for codigo in registro["codes"]:
            sumas[codigo] = sumas.get(codigo, 0) + registro["value"]
    return dict(sorted(sumas.items()))
